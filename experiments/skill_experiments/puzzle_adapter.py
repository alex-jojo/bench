"""Puzzle-owned prompts, public transitions, strict one-step parser and scoring."""
from copy import deepcopy
import json
from pathlib import Path

from state_transition_protocol import prediction_question

from state_prediction_env import puzzle_prompts
from state_prediction_env.session import PredictionSession, read_questions
from .adapters import read


class PuzzleAdapter:
    name = "puzzle"
    prompt_profile = "english_transition_v2_repaired12_shared_pipeline"
    record_mode = "combined"
    evolution_stages = ("map", "merge", "translation", "verification", "apply", "map_patterns")

    def __init__(self, data, prompt_dir=None):
        self.data = Path(data)
        self.prompt_dir = Path(prompt_dir) if prompt_dir else Path(puzzle_prompts.__file__).parent / "prompts/english_transition_v3_format"
        if self.prompt_dir.name == "english_transition_v3_format":
            self.prompt_profile = "english_transition_v3_format_repaired12_shared_pipeline"

    def text(self, name):
        return (self.prompt_dir / name).read_text(encoding="utf-8")

    def instances(self):
        return sorted(p.name for p in self.data.iterdir() if p.is_dir() and (p / "public/training/learner_pack.json").is_file())

    def root(self, instance):
        if instance not in self.instances():
            raise ValueError("unknown puzzle instance")
        return self.data / instance

    def pack(self, instance):
        return read(self.root(instance) / "public/training/learner_pack.json")

    def training(self, instance):
        pack = self.pack(instance)
        traces = sorted(pack["trajectories"], key=lambda row: row["id"])
        if len(traces) != 20 or {row["id"] for row in traces} != {f"H{i:02d}" for i in range(1, 21)}:
            raise ValueError("expected twenty frozen puzzle attempts")
        if sum(trace["terminal_reward"] for trace in traces) != 10:
            raise ValueError("expected ten successes and ten terminal failures")
        return [{"id": trace["id"], "instance_id": instance, "trace": trace} for trace in traces]

    def training_id(self, row):
        return row["id"]

    def success(self, row):
        reward = row["trace"]["terminal_reward"]
        if type(reward) is not int or reward not in (0, 1):
            raise ValueError("invalid recorded terminal reward")
        return reward == 1

    def questions(self, instance):
        questions = read_questions(self.root(instance))
        if len(questions) != 12 or {q["id"] for q in questions} != {f"T{i:02d}" for i in range(1, 13)}:
            raise ValueError("expected twelve frozen puzzle questions")
        return questions

    def induction_messages(self, instance, trace_id=None):
        return puzzle_prompts.induction_messages(self.root(instance), trace_id)

    def analysis_messages(self, row):
        label = "success" if self.success(row) else "error"
        pack = self.pack(row["instance_id"])
        if row["trace"] not in pack["trajectories"]:
            raise ValueError("analysis record differs from the public pack")
        return [{"role": "system", "content": self.text(label + "_analysis_system.txt")},
                {"role": "user", "content": self.text(label + "_analysis_user.txt").replace(
                    "{agent_log}", puzzle_prompts.render_log(pack, row["trace"]))}]

    def public_rules(self, instance):
        return puzzle_prompts.merge_context(self.root(instance))

    def seed(self):
        return self.text("initial_SKILL.md")

    def refinement_history(self, instance, record):
        return json.loads(puzzle_prompts.render_log(self.pack(instance), record["trace"]))

    def evolution_system(self, stage):
        if stage not in self.evolution_stages:
            raise ValueError("unsupported evolution stage")
        return self.text(stage + "_system.txt")

    def experiences(self, instance):
        return puzzle_prompts.render_log(self.pack(instance), include_context=False)

    def complete_rules(self, instance):
        return json.dumps(puzzle_prompts.rule_context(self.root(instance)), indent=2)

    def session(self, instance, question):
        return PuzzleEpisode(self, instance, question)

    def prompt_sources(self):
        return [Path(puzzle_prompts.__file__), *sorted(self.prompt_dir.glob("*"))]

    def public_runtime_sources(self):
        import state_transition_protocol
        return [Path(state_transition_protocol.__file__)]

    def runtime_sources(self):
        from state_prediction_env.adapter import PuzzleAdapter as EnvironmentAdapter
        return [Path(__file__), *EnvironmentAdapter(self.data).runtime_sources()]


class PuzzleEpisode:
    max_calls = 1

    def __init__(self, adapter, instance, question):
        self.adapter, self.instance = adapter, instance
        self.question = prediction_question(deepcopy(question), "button")
        initial = PredictionSession.load(adapter.root(instance), question["id"])
        if initial.question != self.question:
            raise ValueError("question differs from frozen dataset")
        self.env, self.done, self.error = initial, False, None

    def messages(self, kind, context):
        return puzzle_prompts.messages_with_reference(
            self.adapter.root(self.instance), self.question["id"], kind, context)

    def step(self, final, usable=True):
        if self.done:
            raise RuntimeError("puzzle allows one independent submission")
        if usable:
            event = self.env.submit_text(final)
            self.error = event.get("error")
        else:
            self.error = "incomplete or missing model submission"
            event = {"recorded": False, "terminal": True, "error": self.error}
        self.done = True
        return {"call": deepcopy(self.env.prediction), "parse_error": self.error, "observation": event}

    def grade(self):
        if not self.done:
            raise RuntimeError("cannot grade an unfinished puzzle question")
        # The gold board is first read only after the independent model output.
        answer = read(self.adapter.root(self.instance) / "private/answers.json")[self.question["id"]]
        prediction = self.env.prediction
        return {"success": bool(prediction and prediction["next_state"] == answer["next_state"]),
                "prediction": deepcopy(prediction), "expected": answer["next_state"],
                "transition": answer["diagnostics"]["transition"], "glyph": answer["diagnostics"]["glyph"],
                "termination_reason": "submitted" if prediction else "invalid_or_missing_submission"}

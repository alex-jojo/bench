"""Environment-owned data, prompts, interaction semantics and scoring."""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from email_classification_env import MailDataset

from .public_rules import with_public_rules
from . import bool_protocol
from .execution_reference import with_reference
from .model import json_object


def read(path):
    return json.loads(Path(path).read_bytes())


def jsonl(path):
    return [json.loads(line) for line in Path(path).read_bytes().splitlines() if line.strip()]


def reference_block(kind, context):
    if kind == "none":
        if context:
            raise ValueError("no-context condition must be empty")
        return "\nNo organization rules, training experiences or learned skill are supplied.\n"
    if kind not in ("rules", "experiences", "skill") or not context.strip():
        raise ValueError("nonempty isolated reference context required")
    return f"\n<reference_context kind=\"{kind}\">\n{context}\n</reference_context>\n"


class PR01Adapter:
    name = "pr01"
    prompt_profile = "pr01_english_applicability_v2_format_pipeline"
    record_mode = "combined"

    def __init__(self, data, prompt_dir=None):
        from parallel_review_env import review_prompts
        self.data, self.prompts = Path(data), review_prompts
        self.prompt_dir = Path(prompt_dir) if prompt_dir is not None else self.prompts.PROMPTS
        self.prompt_profile = self.prompt_dir.name + "_pipeline"

    def instances(self):
        return ["PR01"]

    def public_rules(self, instance):
        return self.prompts.PUBLIC_INTERFACE

    def training(self, instance):
        return self.prompts.public_episodes(self.data)

    def training_id(self, row):
        return row["id"]

    def success(self, row):
        return row["outcome"]["task_success"]

    def questions(self, instance):
        return jsonl(self.data / "public/test/questions.jsonl")

    def induction_messages(self, instance, trace_id=None):
        return with_public_rules(self.prompts.induction_messages(self.data, trace_id),
                                 self.prompts.REVIEW_RULES + self.prompts.TRAINING_CONTEXT)

    def analysis_messages(self, row):
        return self.prompts.analysis_messages(row, self.prompt_dir)

    def seed(self):
        return self.prompts.SEED

    def evolution_system(self, stage):
        return self.prompts.evolution_system(stage, self.prompt_dir)

    def experiences(self, instance):
        return self.prompts.render_log(self.training(instance))

    def complete_rules(self, instance):
        # This author-side branch is called only for the explicit given-rules condition.
        from parallel_review_env.run_qwen import POLICY
        return POLICY.split("\n", 1)[1]

    def session(self, instance, question):
        return PR01Episode(self, question)

    def prompt_sources(self):
        return [Path(self.prompts.__file__), self.prompts.PROMPTS.parent / "training_rewards.txt",
                *self.prompt_dir.glob("*.txt")]

    def runtime_sources(self):
        from parallel_review_env import core, catalog
        return [Path(core.__file__), Path(catalog.__file__)]


def review_initial(question):
    initial = deepcopy(question["initial"])
    # Neutral instruction is identical across all six conditions; prevents the old
    # contradictory 'policy not provided' sentence in the given-policy condition.
    initial["request"] = ("Complete all applicable checks for the current supplier application using any supplied reference context. "
        "Submit findings and evidence from this episode. If any applicable material is inconsistent use request_changes; otherwise approve.")
    return initial


def review_observation(question, tools):
    return {"initial_observation": review_initial(question), "tools": tools}


class PR01Episode:
    max_calls = 12

    def __init__(self, adapter, question):
        from parallel_review_env.core import Session
        self.adapter, self.question = adapter, question
        # Backend case is private and never rendered into model messages.
        self.env = Session(read(adapter.data / "private/cases" / (question["id"] + ".json")), budget=self.max_calls)
        self.done = False

    def messages(self, kind, context):
        p = self.adapter.prompts
        payload = review_observation(self.question, read(getattr(self, "data_root", self.adapter.data) / "public/tools.json"))
        return with_public_rules([{"role": "system", "content": p.TEST_SYSTEM},
                {"role": "user", "content": json.dumps(with_reference(payload, kind, context), ensure_ascii=False, separators=(",", ":"))}],
            self.adapter.public_rules(getattr(self, "instance", "PR01")))

    def step(self, final, usable=True):
        error, call = None, None
        try:
            if not usable:
                raise ValueError("incomplete model output")
            call = json_object(final)
            if set(call) != {"tool", "arguments"} or not isinstance(call["tool"], str) or not isinstance(call["arguments"], dict):
                raise ValueError("expected exactly tool:string and arguments:object")
        except json.JSONDecodeError as exc:
            if exc.msg == "Extra data" and exc.doc[exc.pos:].strip() == "}":
                error = "Extra closing brace after the JSON value. Remove the final '}'."
            else:
                error = f"Invalid JSON at character {exc.pos + 1}. {exc.msg}."
        except (ValueError, TypeError) as exc:
            error = str(exc)
        if error:
            event = self.env.format_error()
            message = f"No tool ran. {error}"
            if not event["done"]:
                message += " Correct the format and resend the call."
            event["observation"]["error"] = message
        else:
            event = self.env.step(call["tool"], call["arguments"])
        self.done = self.env.done
        return {"call": call if not error else None, "parse_error": error, "observation": event}

    def grade(self):
        result = self.env.evaluation()
        return {"success": result["task_success"], "process_points": result["points"],
                "max_process_points": result["max_points"], "process_rate": result["points"] / result["max_points"],
                "termination_reason": result["termination_reason"], "environment_result": result}


class MailAdapter:
    name = "mail_mixed"
    record_mode = "combined"
    compact_bool_prompt = False
    feedback_version = "classification_correctness_only_v1"

    def __init__(self, data, prompt_dir=None):
        self.data = Path(data)
        self.prompt_dir = Path(prompt_dir) if prompt_dir else (
            Path(__file__).resolve().parents[2] / "tasks/boolean/email-priority/source/prompts/mail_mixed_english_v4_trace2skill")
        profile = read(self.prompt_dir / "profile_manifest.json")["profile"]
        if profile != "mail_mixed_english_v4_trace2skill":
            raise ValueError("Mixed-mail baselines require the MX correctness-feedback prompt profile")
        self.prompt_profile = profile + "_shared_pipeline"
        suite = self.data / "SUITE.json"
        if not suite.is_file() and self.data.parent.name == "instances":
            suite = self.data.parents[1] / "SUITE.json"
        self.bool_protocol = suite.is_file() and read(suite).get("version") == "mail_priority_balanced_en_v1"
        if self.bool_protocol:
            self.prompt_profile = bool_protocol.PROTOCOL + "_mx_urgency_v2_" + bool_protocol.SKILL_SCHEMA
        if suite.is_file() and read(suite).get("version") not in {"mail_priority_balanced_en_v1", "simple_bool_v4_mixed20_coretest12_v1"}:
            raise ValueError("Expected a supported 12-case mail suite")
        if any(not (self.root(i) / "test12/public/questions.jsonl").is_file() for i in self.instances()):
            raise ValueError("Expected test12 for each mixed-mail instance")

    def text(self, name):
        return (self.prompt_dir / name).read_text(encoding="utf-8")

    def instances(self):
        return sorted(p.name for p in (self.data / "instances").iterdir() if p.is_dir()) if (self.data / "instances").is_dir() else [self.data.name]

    def root(self, instance):
        return self.data / "instances" / instance if (self.data / "instances").is_dir() else self.data

    def training_id(self, row):
        return row["id"]

    def questions(self, instance):
        questions = jsonl(self.root(instance) / "test12/public/questions.jsonl")
        if (self.data / "SUITE.json").is_file() and len({q["id"] for q in questions}) != 12:
            raise ValueError("Expected twelve distinct core12 questions per instance")
        if (len(questions) != len({q["id"] for q in questions})
                or any(q["initial_observation"].get("feedback_mode") != self.feedback_version
                       or q["id"] != q["initial_observation"]["email"]["id"] for q in questions)):
            raise ValueError("Invalid mixed-mail test IDs or feedback mode")
        return questions

    def seed(self):
        return self.text("initial_SKILL.md")

    def evolution_system(self, stage):
        if self.bool_protocol and stage in ("translation", "verification"):
            return self.text(stage + "_system.txt").rstrip() + "\n\n" + bool_protocol.public_structure("MX")
        return self.text(stage + "_system.txt")

    def complete_rules(self, instance):
        if self.bool_protocol:
            policy = read(self.root(instance) / "author/policy.json")
            rules = [(bool_protocol.condition_text(row["any_of"]), row["label"]) for row in policy["rules"]]
            return bool_protocol.policy_text(rules, policy["default"])
        return (self.root(instance) / "author/policy.md").read_text(encoding="utf-8")

    def training(self, instance):
        rows = self.raw_training(instance)
        if self.bool_protocol:
            return [bool_protocol.skill_trajectory("MX", row) for row in rows]
        return rows

    def public_rules(self, instance):
        if self.bool_protocol:
            return bool_protocol.public_rules("MX", compact=self.compact_bool_prompt)
        return self.text("shared_public_semantics.txt").strip()

    def raw_training(self, instance):
        path = self.root(instance) / "training20/trajectories.jsonl"
        rows = jsonl(path)
        contract = read(path.with_name("LABEL_CONTRACT.json"))
        schemas = {"mixed_correctness_only_synthetic_v1"}
        if self.bool_protocol:
            schemas.add(bool_protocol.SKILL_SCHEMA)
        if (contract.get("schema") not in schemas
                or contract.get("trajectory_sha256") != hashlib.sha256(path.read_bytes()).hexdigest()
                or contract.get("public_feedback_version") != self.feedback_version
                or contract.get("successes") != 10 or contract.get("failures") != 10):
            raise ValueError("Mixed mail label contract is missing or mismatched")
        if len(rows) != 20 or len({r["id"] for r in rows}) != 20:
            raise ValueError("Expected twenty distinct mixed mail training records")
        if contract["schema"] == bool_protocol.SKILL_SCHEMA:
            outcomes = [bool_protocol.skill_outcome(row) for row in rows]
        else:
            outcomes = [self.success(row) for row in rows]
            rows = [bool_protocol.public_replay(row) for row in rows]
        if Counter(outcomes) != {True: 10, False: 10}:
            raise ValueError("Expected ten successful and ten failed mail submissions")
        return rows

    def success(self, row):
        if self.bool_protocol and set(row) == {"id", "initial_observation", "steps"}:
            return bool_protocol.skill_outcome(row)
        if (row.get("source") != "synthetic_author_action_with_correctness_only_offline_replay"
                or row.get("synthetic") is not True or row.get("is_real_model_rollout") is not False
                or type(row.get("model_calls")) is not int or row["model_calls"] != 0
                or row.get("contains_native_thinking") is not False
                or type(row.get("task_success")) is not bool):
            raise ValueError("Expected explicit synthetic mixed-mail provenance and outcome")
        steps = row.get("steps", [])
        if len(steps) != 1:
            raise ValueError("Mixed mail requires exactly one recorded submission")
        step = steps[0]
        action, observation = step["action"], step["observation"]
        args = action["arguments"]
        initial = row["initial_observation"]
        if (action.get("name") != "submit_priority" or args.get("email_id") != row["id"]
                or args.get("priority") not in ("P0", "P1", "P2", "P3")
                or initial.get("feedback_mode") != self.feedback_version
                or initial.get("email_count") != 1 or initial["email"].get("id") != row["id"]
                or observation.get("recorded") is not True or observation.get("terminal") is not True
                or observation.get("email_id") != row["id"]
                or type(observation.get("label_correct")) is not bool
                or type(observation.get("task_success")) is not bool
                or observation["label_correct"] != row["task_success"]
                or observation["task_success"] != row["task_success"]
                or {"reference_priority", "correct_label"} & observation.keys()):
            raise ValueError("Mixed mail record must expose consistent correctness-only feedback")
        return row["task_success"]

    def induction_messages(self, instance, trace_id=None):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [r for r in rows if r["id"] == trace_id]
            if len(rows) != 1:
                raise ValueError("Unknown mixed mail training record")
        if self.bool_protocol:
            return bool_protocol.induction_messages("MX", rows)
        scope = "qwen_single_trace_scope.txt" if trace_id else "qwen_all20_scope.txt"
        source = "Synthetic training trajectories with explicit correctness feedback (JSONL), preserved as recorded:"
        return with_public_rules([{"role": "system", "content": self.text("qwen_induction_system.txt") + "\n" + self.text(scope)},
                {"role": "user", "content": source + "\n" +
                 "\n".join(json.dumps(row, ensure_ascii=False) for row in rows)}], self.public_rules(instance))

    def experiences(self, instance):
        if self.bool_protocol:
            return "\n".join(json.dumps(row, ensure_ascii=False) for row in self.raw_training(instance))
        return ("These are synthetic training trajectories with both correct and incorrect submissions. "
                "Use label_correct/task_success: true confirms the submitted priority, false excludes it without revealing the correct class. "
                "A recorded acknowledgement alone does not certify correctness.\n" +
                "\n".join(json.dumps(row, ensure_ascii=False) for row in self.training(instance)))

    def analysis_messages(self, row):
        label = "success" if self.success(row) else "error"
        if self.bool_protocol and "synthetic" in row:
            row = bool_protocol.skill_trajectory("MX", row)
        source = bool_protocol.SKILL_SOURCE + "\n" if self.bool_protocol else ""
        return [{"role": "system", "content": source + self.text(label + "_analysis_system.txt")},
                {"role": "user", "content": self.text(label + "_analysis_user.txt").replace(
                    "{agent_log}", json.dumps(row if self.bool_protocol else bool_protocol.public_replay(row), ensure_ascii=False))}]

    def session(self, instance, question):
        episode = BalancedMailEpisode if self.bool_protocol else MailEpisode
        return episode(self, instance, question)

    def prompt_sources(self):
        names = ("initial_SKILL.md", "qwen_induction_system.txt", "qwen_all20_scope.txt",
                 "qwen_single_trace_scope.txt", "success_analysis_system.txt", "success_analysis_user.txt",
                 "map_system.txt", "merge_system.txt", "translation_system.txt", "verification_system.txt",
                 "test_system_direct.txt", "error_analysis_system.txt", "error_analysis_user.txt",
                 "shared_public_semantics.txt")
        sources = [self.prompt_dir / name for name in names]
        manifest = self.prompt_dir / "profile_manifest.json"
        if manifest.is_file():
            sources.append(manifest)
        return sorted(sources)

    def runtime_sources(self):
        from email_classification_env import dataset, io_utils
        sources = [Path(dataset.__file__), Path(io_utils.__file__), Path(__file__)]
        if self.bool_protocol:
            sources.append(Path(bool_protocol.__file__))
        return sources


class MinimalDirectMailAdapter(MailAdapter):
    """Historical task-only control on the same MX episodes and scoring."""
    name = "mail_mixed_minimal"
    compact_bool_prompt = True

    def __init__(self, data, prompt_dir=None):
        super().__init__(data, prompt_dir)
        self.prompt_profile += "_minimal_direct"

    def text(self, name):
        if name == "test_system_direct.txt":
            name = "test_system_direct_minimal.txt"
        return super().text(name)

    def prompt_sources(self):
        return [p for p in super().prompt_sources() if p.name != "test_system_direct.txt"] + [
            self.prompt_dir / "test_system_direct_minimal.txt"]


class MailEpisode:
    max_calls = 1

    def __init__(self, adapter, instance, question):
        self.adapter, self.instance, self.question = adapter, instance, question
        self.prediction = None
        self.done = False

    def messages(self, kind, context):
        # Remove only the no-reference sentence. Newer profiles place the exact
        # JSON contract after it; splitting here would silently discard it.
        base = self.adapter.text("test_system_direct.txt").replace(
            "\nNo organization policy, learned skill, or historical examples are provided.", "", 1)
        return with_public_rules([{"role": "system", "content": base},
                {"role": "user", "content": json.dumps(with_reference(self.question["initial_observation"], kind, context), ensure_ascii=False)}],
            self.adapter.public_rules(self.instance))

    def step(self, final, usable=True):
        error, action = None, None
        try:
            if not usable:
                raise ValueError("incomplete model output")
            decision = json_object(final)
            if set(decision) != {"thought", "action"} or not isinstance(decision["thought"], str) or not 1 <= len(decision["thought"]) <= 600:
                raise ValueError("expected thought:string and action")
            action = decision["action"]
            if not isinstance(action, dict) or set(action) != {"name", "arguments"} or action["name"] != "submit_priority":
                raise ValueError("only submit_priority is available")
            args = action["arguments"]
            if (not isinstance(args, dict) or not {"email_id", "priority"} <= set(args) or set(args) - {"email_id", "priority", "reason"}
                    or args["email_id"] != self.question["id"] or args["priority"] not in ("P0", "P1", "P2", "P3")
                    or not isinstance(args.get("reason", ""), str)):
                raise ValueError("invalid submission arguments")
            self.prediction = deepcopy(args)
        except (ValueError, TypeError, KeyError) as exc:
            error = str(exc)
        self.done = True
        event = {"recorded": True, "email_id": self.question["id"], "terminal": True} if not error else {"error": error, "terminal": True}
        if not error:
            correct = self.grade()["success"]
            event.update(label_correct=correct, task_success=correct)
        return {"call": action if not error else None, "parse_error": error, "observation": event}

    def grade(self):
        # Gold is first read after the independent model attempt is over.
        if not self.done:
            raise RuntimeError("cannot grade an unfinished episode")
        gold = MailDataset(self.adapter.root(self.instance) / "test12").expected()[self.question["id"]]
        correct = bool(self.prediction and self.prediction["priority"] == gold)
        return {"success": correct, "prediction": self.prediction, "expected": gold,
                "termination_reason": "submitted" if self.prediction else "invalid_or_missing_submission"}


class BalancedMailEpisode(MailEpisode):
    def messages(self, kind, context):
        observation = dict(self.question["initial_observation"], options=list(bool_protocol.PRIORITIES))
        return bool_protocol.messages("MX", observation, kind, context, compact=self.adapter.compact_bool_prompt)

    def step(self, final, usable=True):
        if self.done:
            raise RuntimeError("This email already has a terminal submission.")
        label = bool_protocol.parse_label(final, bool_protocol.PRIORITIES) if usable else None
        self.done = True
        if label is None:
            error = "Expected one JSON label from the listed options." if usable else "incomplete model output"
            return {"call": None, "parse_error": error, "observation": {"error": error, "terminal": True}}
        self.prediction = {"email_id": self.question["id"], "priority": label}
        correct = self.grade()["success"]
        event = {"recorded": True, "email_id": self.question["id"], "terminal": True,
                 "label_correct": correct, "task_success": correct}
        return {"call": {"label": label}, "parse_error": None, "observation": event}


def create_adapter(environment, data, prompt_dir=None):
    if environment == "workflow_dependency":
        from .workflow_suite_adapter import WorkflowAdapter
        return WorkflowAdapter(data)
    if environment == "pr01_legacy_eight":
        from .pr01_legacy_eight import EightCheckAdapter
        return EightCheckAdapter(data, prompt_dir)
    if environment == "mail_mixed_minimal":
        return MinimalDirectMailAdapter(data, prompt_dir)
    if environment in ("mail", "mail_mixed"):
        return MailAdapter(data, prompt_dir)
    if environment == "pr01_suite":
        from .pr01_suite_adapter import PR01SuiteAdapter
        return PR01SuiteAdapter(data, prompt_dir)
    if environment == "puzzle":
        from .puzzle_adapter import PuzzleAdapter
        return PuzzleAdapter(data, prompt_dir)
    classes = {"pr01": PR01Adapter}
    if environment not in classes:
        raise ValueError("unknown environment adapter")
    return classes[environment](data, prompt_dir)

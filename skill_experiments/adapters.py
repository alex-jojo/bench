"""Environment-owned data, prompts, interaction semantics and scoring."""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path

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

    def training(self, instance):
        return self.prompts.public_episodes(self.data)

    def training_id(self, row):
        return row["id"]

    def success(self, row):
        return row["outcome"]["task_success"]

    def questions(self, instance):
        return jsonl(self.data / "public/test/questions.jsonl")

    def induction_messages(self, instance, trace_id=None):
        return self.prompts.induction_messages(self.data, trace_id)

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
        return [Path(self.prompts.__file__), *self.prompt_dir.glob("*.txt")]

    def runtime_sources(self):
        from parallel_review_env import core, catalog
        return [Path(core.__file__), Path(catalog.__file__)]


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
        initial = deepcopy(self.question["initial"])
        # Neutral instruction is identical across all six conditions; prevents the old
        # contradictory 'policy not provided' sentence in the given-policy condition.
        initial["request"] = ("Complete all applicable checks for the current supplier application using any supplied reference context. "
            "Submit findings and evidence from this episode. If any applicable material is inconsistent use request_changes; otherwise approve.")
        system = p.TEST_SYSTEM.replace("The complete applicability policy is not supplied.",
                                      "Use any policy, experience or skill supplied in the reference context.")
        return [{"role": "system", "content": system + reference_block(kind, context)},
                {"role": "user", "content": json.dumps({"initial_observation": initial,
                    "tools": read(getattr(self, "data_root", self.adapter.data) / "public/tools.json")}, ensure_ascii=False, separators=(",", ":"))}]

    def step(self, final, usable=True):
        error, call = None, None
        try:
            if not usable:
                raise ValueError("incomplete model output")
            call = json_object(final)
            if set(call) != {"tool", "arguments"} or not isinstance(call["tool"], str) or not isinstance(call["arguments"], dict):
                raise ValueError("expected exactly tool:string and arguments:object")
        except (ValueError, TypeError) as exc:
            error = str(exc)
        event = self.env.format_error() if error else self.env.step(call["tool"], call["arguments"])
        self.done = self.env.done
        return {"call": call if not error else None, "parse_error": error, "observation": event}

    def grade(self):
        result = self.env.evaluation()
        return {"success": result["task_success"], "process_points": result["points"],
                "max_process_points": result["max_points"], "process_rate": result["points"] / result["max_points"],
                "termination_reason": result["termination_reason"], "environment_result": result}


class MailAdapter:
    name = "mail"
    prompt_profile = "mail_priority_english_v3_format_shared_pipeline"
    record_mode = "success"

    def __init__(self, data, prompt_dir=None):
        self.data = Path(data)
        self.prompt_dir = (Path(prompt_dir) if prompt_dir else
            Path(__file__).resolve().parents[1] / "email_classification_env/prompts/mail_priority_english_v3_format")
        self._verified_synthetic_records = set()
        manifest = self.prompt_dir / "profile_manifest.json"
        if manifest.is_file():
            self.prompt_profile = read(manifest)["profile"] + "_shared_pipeline"

    def text(self, name):
        return (self.prompt_dir / name).read_text(encoding="utf-8")

    def instances(self):
        return sorted(p.name for p in (self.data / "instances").iterdir() if p.is_dir()) if (self.data / "instances").is_dir() else [self.data.name]

    def root(self, instance):
        return self.data / "instances" / instance if (self.data / "instances").is_dir() else self.data

    def training(self, instance):
        path = self.root(instance) / "training20/trajectories.jsonl"
        rows = jsonl(path)
        if len(rows) != 20 or len({row["id"] for row in rows}) != 20:
            raise ValueError("expected twenty distinct labeled mail records per instance")
        for row in rows:
            step, = row["steps"]
            if (step["action"]["name"] != "submit_priority" or step["action"]["arguments"]["priority"] not in ("P0", "P1", "P2", "P3")
                    or step["action"]["arguments"]["email_id"] != row["id"]):
                raise ValueError("unsupported labeled mail record")
        if any(row.get("source") == "synthetic_author_label_with_offline_environment_replay" for row in rows):
            contract = read(path.with_name("LABEL_CONTRACT.json"))
            if (contract.get("schema") != "verified_synthetic_mail_labels_v1"
                    or contract.get("source") != "synthetic_author_label_with_offline_environment_replay"
                    or contract.get("count") != 20 or contract.get("all_labels_verified") is not True
                    or contract.get("trajectory_sha256") != hashlib.sha256(path.read_bytes()).hexdigest()):
                raise ValueError("synthetic mail label contract is missing or mismatched")
            for row in rows:
                self._verified_synthetic_records.add(self._record_hash(row))
        return rows

    @staticmethod
    def _record_hash(row):
        return hashlib.sha256(json.dumps(row, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()

    def training_id(self, row):
        return row["id"]

    def success(self, row):
        # This adapter is specifically for the approved gold-labeled Boolean12
        # dataset. Success is not inferred from the record_only acknowledgement.
        source_ok = row["source"] in ("synthetic_designer_authored", "synthetic_rule_derived_author_explanation")
        if row["source"] == "synthetic_author_label_with_offline_environment_replay":
            source_ok = self._record_hash(row) in self._verified_synthetic_records
        if (not source_ok or row.get("synthetic") is not True or row.get("is_real_model_rollout") is not False):
            raise ValueError("gold-label semantics must be specified for another mail dataset")
        return True

    def questions(self, instance):
        return jsonl(self.root(instance) / "test30/public/questions.jsonl")

    def induction_messages(self, instance, trace_id=None):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [row for row in rows if row["id"] == trace_id]
            if len(rows) != 1:
                raise ValueError("unknown training record")
        scope = "qwen_single_trace_scope.txt" if trace_id else "qwen_all20_scope.txt"
        return [{"role": "system", "content": self.text("qwen_induction_system.txt") + "\n" + self.text(scope)},
                {"role": "user", "content": "Labeled email training records (JSONL), preserved as recorded:\n" +
                 "\n".join(json.dumps(row, ensure_ascii=False) for row in rows)}]

    def analysis_messages(self, row):
        if not self.success(row):
            raise ValueError("current mail profile is explicitly success-only")
        return [{"role": "system", "content": self.text("success_analysis_system.txt")},
                {"role": "user", "content": self.text("success_analysis_user.txt").replace("{agent_log}", json.dumps(row, ensure_ascii=False))}]

    def seed(self):
        return self.text("initial_SKILL.md")

    def evolution_system(self, stage):
        return self.text(stage + "_system.txt")

    def experiences(self, instance):
        return "These are supplied gold-labeled training records, not live submission acknowledgements.\n" + "\n".join(
            json.dumps(row, ensure_ascii=False) for row in self.training(instance))

    def complete_rules(self, instance):
        return (self.root(instance) / "author/policy.md").read_text(encoding="utf-8")

    def session(self, instance, question):
        return MailEpisode(self, instance, question)

    def prompt_sources(self):
        names = ("initial_SKILL.md", "qwen_induction_system.txt", "qwen_all20_scope.txt",
                 "qwen_single_trace_scope.txt", "success_analysis_system.txt", "success_analysis_user.txt",
                 "map_system.txt", "merge_system.txt", "translation_system.txt", "verification_system.txt",
                 "test_system_direct.txt")
        sources = [self.prompt_dir / name for name in names]
        manifest = self.prompt_dir / "profile_manifest.json"
        if manifest.is_file():
            sources.append(manifest)
        return sorted(sources)

    def runtime_sources(self):
        return []  # The one-step environment implementation lives in this adapter module.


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
        return [{"role": "system", "content": base + reference_block(kind, context)},
                {"role": "user", "content": "Initial Observation:\n" + json.dumps(self.question["initial_observation"], ensure_ascii=False)}]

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
        return {"call": action if not error else None, "parse_error": error, "observation": event}

    def grade(self):
        # Gold is first read after the independent model attempt is over.
        if not self.done:
            raise RuntimeError("cannot grade an unfinished episode")
        answers = read(self.adapter.root(self.instance) / "test30/author/answer_key.json")["answers"]
        gold = next(row["correct_label"] for row in answers if row["id"] == self.question["id"])
        correct = bool(self.prediction and self.prediction["priority"] == gold)
        return {"success": correct, "prediction": self.prediction, "expected": gold,
                "termination_reason": "submitted" if self.prediction else "invalid_or_missing_submission"}


def create_adapter(environment, data, prompt_dir=None):
    if environment == "mail_mixed":
        from .mixed_mail_adapter import MixedMailAdapter
        return MixedMailAdapter(data, prompt_dir)
    if environment == "pr01_suite":
        from .pr01_suite_adapter import PR01SuiteAdapter
        return PR01SuiteAdapter(data, prompt_dir)
    if environment == "br01":
        from .business_adapter import BusinessAdapter
        return BusinessAdapter(data, prompt_dir)
    if environment == "puzzle":
        from .puzzle_adapter import PuzzleAdapter
        return PuzzleAdapter(data, prompt_dir)
    classes = {"mail": MailAdapter, "pr01": PR01Adapter}
    if environment not in classes:
        raise ValueError("unknown environment adapter")
    return classes[environment](data, prompt_dir)

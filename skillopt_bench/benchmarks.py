"""Load the frozen benchmark adapters and expose only public history to induction."""
import json
from pathlib import Path
from skill_experiments import bool_protocol
from skill_experiments.adapters import create_adapter, jsonl


ROOT = Path(__file__).resolve().parents[1]
BOOL = {"mail": "MX", "order": "OD", "routing": "CO", "hotel": "HT"}
DATA = {
    "mail": ROOT / "storage/balanced_mail_order_en_v1/mail",
    "order": ROOT / "storage/balanced_mail_order_en_v1/order",
    "routing": ROOT / "code_review_routing_pilot/data12_balanced",
    "hotel": ROOT / "hotel_booking_env",
    "pr": ROOT / "storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data",
    "puzzle": ROOT / "data/puzzle12_short_v5",
    "workflow": ROOT / "storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data",
}


def load_adapter(env, data):
    if env in ("order", "routing", "hotel"):
        return BooleanSuite(env, data)
    return create_adapter({"mail": "mail", "pr": "pr01_suite", "puzzle": "puzzle",
                           "workflow": "workflow_dependency"}[env], data)


class BooleanSuite:
    def __init__(self, env, data):
        self.family, self.data = BOOL[env], Path(data)
        if env in ("routing", "hotel") and self.data.resolve() != DATA[env].resolve():
            raise ValueError(f"The native {env} scorer uses its published dataset at {DATA[env]}")

    def instances(self):
        if self.family == "HT":
            from hotel_booking_env import COMPANIES
            return COMPANIES
        parent = self.data / "instances" if self.family == "OD" else self.data
        return sorted(p.name for p in parent.glob(self.family + "[0-9][0-9]") if p.is_dir())

    def training(self, instance):
        if self.family == "HT":
            return json.loads((self.data / "historical_references.json").read_bytes())[instance]["history"]
        if self.family == "OD":
            return jsonl(self.data / "instances" / instance / "training20/trajectories.jsonl")
        return jsonl(self.data / instance / "public/training20.jsonl")

    def questions(self, instance):
        if self.family == "HT":
            from hotel_booking_env import questions
            return questions(instance)
        parent = self.data / "instances" if self.family == "OD" else self.data
        return jsonl(parent / instance / "public/test12.jsonl")

    def session(self, instance, question):
        return BooleanEpisode(self, instance, question)


class BooleanEpisode:
    max_calls = 1

    def __init__(self, suite, instance, question):
        self.suite, self.instance, self.question = suite, instance, question
        self.done = False

    def messages(self, kind, context):
        fields = ("task", bool_protocol.INPUT_FIELDS[self.suite.family], "options")
        return bool_protocol.messages(self.suite.family, {k: self.question[k] for k in fields}, kind, context)

    def step(self, final, usable=True):
        if self.done:
            raise RuntimeError("This question has already been answered")
        qid = self.question["id"]
        label = bool_protocol.parse_label(final, self.question["options"]) if usable else None
        correct = False
        if label is not None:
            if self.suite.family == "OD":
                from order_checkout_env.environment import OrderEnvironment
                episode = OrderEnvironment(self.instance, qid, data_dir=self.suite.data)
                correct = episode.submit(label)["label_correct"]
            elif self.suite.family == "CO":
                from code_review_routing_pilot.episode import score
                correct = score(self.instance, qid, final, balanced=True)["correct"]
            else:
                from hotel_booking_env import score
                correct = score(self.instance, self.question, final)["task_success"]
        self.result = {"success": correct, "valid": label is not None}
        self.done = True
        return {"call": {"label": label}, "parse_error": None if label is not None else "Invalid submission",
                "observation": {"correct": correct}}

    def grade(self):
        return self.result


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def public_context(env, adapter, instance):
    if env == "mail":
        return adapter.text("shared_public_semantics.txt")
    if env == "pr":
        tools = json.loads((adapter.root(instance) / "public/tools.json").read_bytes())
        return adapter.prompts.PUBLIC_INTERFACE + "\n" + adapter.prompts.RULE_OBJECTIVE + "\n" + compact(tools)
    if env == "puzzle":
        from state_prediction_env.puzzle_prompts import public_context as board_context, RULE_OBJECTIVE
        return RULE_OBJECTIVE + "\n" + compact(board_context(adapter.pack(instance)))
    return compact(json.loads((adapter.data / "public/TRAINING_SHARED.json").read_bytes()))


def history(env, adapter, instance):
    if env in BOOL and (env != "mail" or adapter.bool_protocol):
        for row in sorted(adapter.training(instance), key=lambda r: r["id"]):
            initial = row["initial_observation"]
            hard = int(bool_protocol.skill_outcome(row))
            step, = row["steps"]
            yield ({"id": row["id"], "hard": hard, "soft": float(hard), "task_type": env, "n_turns": 1,
                    "task_description": f"{instance}: recorded benchmark task {row['id']}",
                    "target_system_prompt": bool_protocol.messages(BOOL[env], initial)[0]["content"]},
                   [{"role": "user", "content": compact(initial)},
                    {"step": 1, "action": compact(step["action"]), "env_feedback": compact(step["observation"])}])
        return
    context = public_context(env, adapter, instance)
    for row in sorted(adapter.training(instance), key=adapter.training_id):
        ident = adapter.training_id(row)
        hard = int(adapter.success(row))
        soft = float(hard)
        trace = row["trace"] if env == "puzzle" else row
        initial = trace["initial_observation"] if env in {"mail", "puzzle"} else trace["initial"]
        messages = [{"role": "user", "content": compact(initial)}]
        for number, step in enumerate(trace["steps"], 1):
            if env == "puzzle":
                feedback = {"after": step["after"]}
                action = {"before": step["before"], "action": step["action"]}
            else:
                action = step["action"]
                feedback = step["observation"]
            event = {"step": number, "action": compact(action), "env_feedback": compact(feedback)}
            messages.append(event)
            if "reward" in step:
                messages.append({"role": "system", "content": compact({"historical_reward": step["reward"]})})
            if step.get("thought"):
                messages.append({"role": "note", "content": "Synthetic script annotation: " + step["thought"]})
        if env == "puzzle":
            messages.append({"step": len(trace["steps"])+1, "action": compact(trace["end_action"]),
                             "env_feedback": compact(trace["terminal_observation"])})
            outcome = {"terminal_reward": trace["terminal_reward"], "end_reason": trace["end_reason"]}
        elif env == "workflow":
            outcome = trace["terminal"]
            soft = float(outcome["necessary_output_process_score"])
        elif env == "pr":
            outcome = trace["outcome"]
        else:
            outcome = {"task_success": trace["task_success"]}
        messages.append({"role": "system", "content": compact({"historical_outcome": outcome})})
        result = {"id": ident, "hard": hard, "soft": soft, "task_type": env,
                  "task_description": f"{instance}: recorded benchmark task {ident}",
                  "n_turns": sum("action" in message for message in messages),
                  "target_system_prompt": context,
                  "history_source": trace.get("source", "synthetic_environment_replay")}
        yield result, messages

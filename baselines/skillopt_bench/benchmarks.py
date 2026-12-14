"""Expose public benchmark history to offline induction."""
import json
from skill_experiments import bool_protocol
from skill_experiments.public_rules import skill_rules
from skill_experiments.published_benchmarks import BOOL, DATA, ROOT, BooleanEpisode, BooleanSuite, load_adapter


STATE_CONTROLS = {"tank": "valve", "queue_editor": "key", "rail_junction": "key"}


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def history(env, adapter, instance):
    records = adapter.training(instance)
    context = skill_rules(adapter, instance, records)
    if env in BOOL and (env != "mail" or adapter.bool_protocol):
        for row in sorted(records, key=lambda r: r["id"]):
            initial = row["initial_observation"]
            hard = int(bool_protocol.skill_outcome(row))
            step, = row["steps"]
            yield ({"id": row["id"], "hard": hard, "soft": float(hard), "task_type": env, "n_turns": 1,
                    "task_description": f"{instance}: recorded benchmark task {row['id']}",
                    "target_system_prompt": context},
                   [{"role": "user", "content": compact(initial)},
                    {"step": 1, "action": compact(step["action"]), "env_feedback": compact(step["observation"])}])
        return
    for row in sorted(records, key=adapter.training_id):
        ident = adapter.training_id(row)
        hard = int(adapter.success(row))
        soft = float(hard)
        trace = row["trace"] if env == "puzzle" else row
        if env in STATE_CONTROLS:
            initial = {key: trace[key] for key in ("initial", "goal", "budget")}
        elif env in {"mr", "ol"} and "messages" in trace:
            initial = trace["messages"][1]["content"]
        elif env == "ol" and "initial" not in trace:
            initial = {k: v for k, v in trace.items() if k not in ("steps", "task_success", "outcome")}
        else:
            initial = trace["initial_observation"] if env in {"mail", "puzzle"} else trace["initial"]
        messages = [{"role": "user", "content": initial if isinstance(initial, str) else compact(initial)}]
        for number, step in enumerate(trace["steps"], 1):
            if env == "puzzle" or env in STATE_CONTROLS:
                control = STATE_CONTROLS.get(env, "action")
                action = {"before": step["before"], control: step[control]}
                feedback = {"after": step["after"]}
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
        elif env in STATE_CONTROLS:
            outcome = {"reward": trace["reward"]}
        elif env in {"workflow", "grouped_ledger"}:
            outcome = trace["terminal"]
            soft = float(outcome["necessary_output_process_score"])
        elif env in {"pr", "gb", "component_upgrade", "floor_plan"} or (env in {"mr", "ol"} and "outcome" in trace):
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

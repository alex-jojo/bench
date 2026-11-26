"""Separate native skill-authoring context from the environment's execution prompt."""
import json
from english_inputs import english_text


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def make_creation_inputs(driver, adapter, item, question, baseline_input):
    """Build from the frozen public observation; leave the execution messages untouched."""
    if driver.task_inputs(adapter, item, question) != baseline_input:
        raise ValueError(f"Frozen public input changed for {item['key']}/{question['id']}")

    environment = item["environment"]
    observation = json.loads(baseline_input["initial_observation"])
    actions = json.loads(baseline_input["action_space"])
    if environment == "pr01_suite":
        if observation["tools"] != actions:
            raise ValueError("PR observation and public action schema disagree")
        observation = observation["initial_observation"]
        # Both the imperative request and the turn-format protocol are for the
        # answering agent. Their task goal and domain constraints are expressed below.
        observation.pop("protocol")
        observation.pop("request")
    elif environment == "workflow_dependency":
        if observation.pop("tools") != actions:
            raise ValueError("Workflow observation and public action schema disagree")
    elif environment != "puzzle":
        raise ValueError("Unknown environment: " + environment)
    context = adapter.public_rules(item["instance"])
    return {key: english_text(value) for key, value in {
        "query": baseline_input["query"], "context": context.strip(),
        "initial_observation": compact(observation), "action_space": baseline_input["action_space"],
    }.items()}

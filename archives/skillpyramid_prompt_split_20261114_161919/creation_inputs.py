"""Separate native skill-authoring context from the environment's execution prompt."""
import json
from offline_skill_pyramid.english_inputs import english_text


AUTHORING_PROTOCOL = "native_skill_authoring_context_v1"


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def authoring_rules(adapter, item):
    if item["environment"] == "pr01_suite":
        from experiments.four_systems.public_rules import public_rules
        return public_rules(item["instance"], for_skill_creation=True)
    return adapter.public_rules(item["instance"])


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
    context = authoring_rules(adapter, item)
    return {key: english_text(value) for key, value in {
        "query": baseline_input["query"], "context": context.strip(),
        "initial_observation": compact(observation), "action_space": baseline_input["action_space"],
    }.items()}

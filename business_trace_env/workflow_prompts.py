"""BR01 English dependency-learning prompts and public-only request preparation."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

PROFILE = "english_dependency_v1"
PROMPTS = Path(__file__).parent / "prompts" / PROFILE

LEARNING_OBJECTIVE = """Recover a reusable workflow from the recorded business-tool interactions.
Infer which information or artifacts each action needs, which earlier results supply its arguments, and which ordering constraints actually follow from those dependencies.
Use tool observations, process rewards, and terminal outcomes to distinguish necessary work from redundant actions and accidental success. An observed order alone does not establish a required order.
Check candidate workflows against both successful and unsuccessful attempts. Keep informative errors, zero-reward calls, repeated calls, and single counterexamples when they distinguish competing explanations.
Separate final-answer correctness, acquisition of the required target records, and call cost. A returned candidate set containing a target record is not proof that the agent selected the right record.
Apply the inferred dependencies to new tasks, using valid information already supplied and the currently available tools. Treat the supplied local business filters and scoring protocol as given.
Ground claims in the public records. Distinguish observations from inferences and state uncertainty when the available evidence does not identify a dependency or parameter source.
Write the skill in English."""

PUBLIC_INTERFACE = """Each task provides a business request, input fields, local selection rules, a tool-call budget, and the currently available tool schemas.
Some tasks also supply full records: validated_target_records are verified for the current task; additional_records are real but are not promised to belong to its target chain. Use only IDs present in the task or returned observations. An ID alone is not a full-record acquisition.
Use one tool action per turn. Finish by calling submit_answer with an answer object containing order_id, warehouse_id, person_id, and email. Submission ends the episode; invalid calls also consume budget.
Training feedback rewards the first acquisition of each required target record and a correct final submission. A candidate set containing the target counts as acquisition; selection is checked through subsequent arguments and the final answer. Repeats, failures, and unrelated records add no progress. Valid initial records count as existing achievements, not newly earned rewards.
Full success requires a correct answer and complete required-record coverage. Test observations hide process rewards and correctness. Apply only the local business rules and tool capabilities supplied for the current task."""

INDUCTION_SYSTEM = (
    "You are learning a reusable workflow skill from recorded business-tool interactions.\n\n"
    + LEARNING_OBJECTIVE
    + "\n\nReturn one concise, executable Markdown skill. Describe supported prerequisites and parameter bindings, "
      "an application procedure that reuses valid available records, and unresolved uncertainty. "
      "Keep task-specific IDs and step citations in evidence, not as rules for new tasks. "
      "Do not invent private reasoning or assert unobserved counterfactual outcomes."
)

INDUCTION_USER_TEMPLATE = """The following document contains complete public recorded experience. Shared values are stored once using the included reversible reading instructions; every original action, observation, reward, and terminal result is retained.
The records are synthetic scripts executed by the environment, not model rollouts. No original private reasoning is present.

<recorded_experience>
{agent_log}
</recorded_experience>

Infer only what these supplied records support. With a single record, retain uncertainty rather than inventing comparisons to other attempts. Return the Markdown skill in English."""

SEED = """---
name: br01-business-workflow
description: Use learned information dependencies and parameter bindings to complete a business lookup with the available tools and records.
---

## Task interface

""" + PUBLIC_INTERFACE + "\n\n## Learning objective\n\n" + LEARNING_OBJECTIVE + "\n"

ANALYSIS_CONTEXT = """# Context You Will Receive
The record contains the public task, local selection rules, initial records when supplied, tool schemas, call budget, every exact tool action, the resulting observation and process feedback, and the recorded terminal outcome.
These are synthetic environment executions, not model rollouts. There is no private reasoning to recover. Determine which records or references were available immediately before each action from the initial context and preceding observations.

# Required Workflow
1. Inspect each action's exact arguments, the records or references already available, its returned data or error, and its process reward. Cite the trajectory ID and step number.
2. Distinguish first target-record acquisition, repeated acquisition, unrelated records, missing references, wrong parameter bindings, final submission, and actual budget exhaustion when the observations support the distinction. Zero reward alone does not establish that an action is unnecessary.
3. Separate terminal answer correctness from accumulated process coverage and call cost. Keep successful observations inside unsuccessful attempts. A successful attempt may contain redundant actions or may use values that happen to coincide.
4. Report supported dependency and parameter-source hypotheses, the observations they explain or contradict, and unresolved alternatives. Do not infer necessity from co-occurrence or chronology. Do not claim a skipped or reordered action would have succeeded unless the supplied evidence establishes it.

# Evidence Constraints
Use only the supplied public records and public contracts. Preserve informative positive and zero-reward observations, errors, and repeats. Do not invent hidden rules, missing submissions, corrected executions, unseen records, or the author's intentions.
The same actual IDs and records must have the same meaning regardless of their presumed source. Matching values in one attempt do not establish that two lookup routes are interchangeable on other tasks.
Keep reusable evidence and uncertainty inside the structured memory items, including the relevant available inputs, exact argument/record relations, reward and step citation. A separate evidence preamble may not reach downstream evolution.
The final skill will be used on new tasks without live process feedback.

"""

ANALYSIS_SUCCESS_USER = """Analyze this complete public record with full_success=true. Successful completion does not establish that every recorded call was necessary.

<agent_log>
{agent_log}
</agent_log>

Write the requested observed evidence and Success Memory Items. Retain informative redundant calls and any unresolved dependency alternatives inside the structured items. Do not turn the observed sequence into a mandatory script."""

ANALYSIS_ERROR_USER = """Analyze this complete public record with full_success=false. Preserve its actual terminal fields, including task_success, process coverage, and termination_reason; a failure of one criterion is not automatically a failure of every criterion.

<agent_log>
{agent_log}
</agent_log>

Write Failure Cause Items for visible execution or outcome failures and Failure Memory Items for reusable observations obtained before failure. Do not invent a private assumption, a missing answer, or an unobserved corrected run."""

TEST_SYSTEM = """Complete the current business lookup using its public request, local rules, available records, tool schemas, and any supplied learned skill.
Use valid information already available. Validated target records are verified for this task; additional records are real but may belong to a different chain. Call only currently listed tools and use only IDs supplied in the task or returned observations.
Each assistant turn must contain exactly one JSON object: {"action":{"name":"tool_name","arguments":{}}}. An optional string thought is allowed. Execute one tool per turn; do not return a batch of planned calls or invent tool results.
Finish with submit_answer and an answer object containing order_id, warehouse_id, person_id, and email. Submission ends the task. Invalid calls consume the supplied budget.
Complete the required work while avoiding redundant calls. Test feedback hides process rewards and correctness; accepted=true only acknowledges receipt of a submission. Keep this task independent of other test cases and do not reuse their facts or IDs."""


def _text(name):
    return (PROMPTS / (name + ".txt")).read_text(encoding="utf-8")


def analysis_system(success):
    heading = ("You are analyzing a recorded successful business-tool attempt to recover reusable workflow dependencies."
               if success else "You are analyzing a recorded unsuccessful business-tool attempt to recover reusable workflow dependencies.")
    output = ("First write an Observed Workflow Evidence section with informative available inputs, "
              "exact tool arguments, returned records or errors, process feedback, and what each observation establishes.\n\n"
              + _text("success_memory_schema")) if success else (
              "Use Failure Cause Items for failures supported by the visible record. If a mental assumption or a causal explanation is not established, state that limit. "
              "Use Failure Memory Items for reusable dependency evidence and uncertainty, including valid observations before failure.\n\n"
              + _text("error_memory_schema"))
    return heading + "\n\n" + LEARNING_OBJECTIVE + "\n\n" + ANALYSIS_CONTEXT + "# Output Requirements\n" + output + "\n\nWrite in English."


def evolution_system(stage):
    if stage not in {"map", "merge", "translation", "verification"}:
        raise ValueError("unknown evolution stage")
    return _text(stage + "_system")


def public_episodes(data):
    # Read public experience only: no private worlds, answers, certificate or test files.
    episodes = [json.loads(line) for line in (Path(data) / "public/training/trajectories.jsonl").read_bytes().splitlines() if line.strip()]
    if len(episodes) != 20 or len({e["id"] for e in episodes}) != 20:
        raise ValueError("expected twenty distinct public BR01 episodes")
    for e in episodes:
        if type(e["final"]["full_success"]) is not bool or type(e["final"]["task_success"]) is not bool:
            raise ValueError("terminal outcome flags must be recorded booleans")
        if not e["synthetic"] or e["model_calls"] != 0 or e["contains_model_reasoning"]:
            raise ValueError("this profile expects the approved synthetic public experience")
    return episodes


def encode_records(episodes):
    """Intern repeated initial contexts and returned data; retain all original JSON values."""
    if not episodes:
        raise ValueError("at least one record is required")
    common = {key: deepcopy(value) for key, value in episodes[0]["initial"].items()
              if all(key in e["initial"] and e["initial"][key] == value for e in episodes)}
    # The rule card may be shared even when task inputs differ.
    contexts = [e["initial"]["task"].get("public_context") for e in episodes]
    common_context = contexts[0] if all(c == contexts[0] for c in contexts) else None
    initials, actions, observations = {}, {}, {}
    initial_index, action_index, observation_index, records = {}, {}, {}, []

    def intern(value, values, index, prefix):
        key = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        if key not in index:
            ident = prefix + str(len(values) + 1)
            index[key] = ident
            values[ident] = deepcopy(value)
        return index[key]

    for episode in episodes:
        record = deepcopy(episode)
        initial = {k: v for k, v in record.pop("initial").items() if k not in common}
        if common_context is not None and "task" in initial:
            del initial["task"]["public_context"]
        record["initial_ref"] = intern(initial, initials, initial_index, "I")
        for event in record["steps"]:
            event["action_ref"] = intern(event.pop("action"), actions, action_index, "A")
            event["observation_ref"] = intern(event.pop("observation"), observations, observation_index, "O")
        records.append(record)
    encoded = {"format": "br01_lossless_shared_records_v1",
        "reading_instructions": "Complete original records with identical values stored once. Reconstruct each initial by combining common_initial with initial_records[initial_ref]; add common_task_context to task.public_context when omitted. Each step's exact original action, including tool and arguments, is action_records[action_ref]; its exact returned observation is observation_records[observation_ref]. All remaining step fields, including step number, reward, progress and terminal fields, are unchanged. Document references are lookups within this input, not extra environment actions. Availability, budget and reward state reset for each trajectory. No facts or steps have been removed, corrected or summarized.",
        "common_initial": common, "common_task_context": common_context, "initial_records": initials,
        "action_records": actions, "observation_records": observations, "trajectories": records}
    if decode_records(encoded) != episodes:
        raise ValueError("record encoding changed the public evidence")
    return encoded


def decode_records(encoded):
    if encoded["format"] != "br01_lossless_shared_records_v1":
        raise ValueError("unknown record format")
    records = []
    for original in encoded["trajectories"]:
        record = deepcopy(original)
        initial = {**deepcopy(encoded["common_initial"]), **deepcopy(encoded["initial_records"][record.pop("initial_ref")])}
        if "public_context" not in initial["task"] and encoded["common_task_context"] is not None:
            initial["task"]["public_context"] = encoded["common_task_context"]
        record["initial"] = initial
        for event in record["steps"]:
            event["action"] = deepcopy(encoded["action_records"][event.pop("action_ref")])
            event["observation"] = deepcopy(encoded["observation_records"][event.pop("observation_ref")])
        records.append(record)
    return records


def render_log(episodes):
    return json.dumps(encode_records(episodes), ensure_ascii=False, separators=(",", ":"))


def induction_messages(data, ident=None):
    episodes = public_episodes(data)
    if ident is not None:
        episodes = [e for e in episodes if e["id"] == ident]
        if not episodes:
            raise ValueError("unknown public trajectory")
    return [{"role": "system", "content": INDUCTION_SYSTEM},
            {"role": "user", "content": INDUCTION_USER_TEMPLATE.replace("{agent_log}", render_log(episodes))}]


def analysis_messages(episode):
    # Full workflow success, not merely an answer-correct shortcut, determines routing.
    success = episode["final"]["full_success"]
    if type(success) is not bool:
        raise ValueError("full_success must be a Boolean")
    user = ANALYSIS_SUCCESS_USER if success else ANALYSIS_ERROR_USER
    return [{"role": "system", "content": analysis_system(success)},
            {"role": "user", "content": user.replace("{agent_log}", render_log([episode]))}]


def execution_messages(initial, skill=None):
    if {"reward", "progress", "cumulative_reward", "task_success", "feedback_contract"} & initial.keys():
        raise ValueError("test initial observation contains author feedback")
    if skill is not None and (not isinstance(skill, str) or not skill.strip()):
        raise ValueError("a provided skill must be a complete nonempty text")
    context = "\nNo learned workflow or historical examples are provided." if skill is None else (
        "\nUse the following frozen learned skill.\n<learned_skill>\n" + skill + "\n</learned_skill>")
    return [{"role": "system", "content": TEST_SYSTEM + context},
            {"role": "user", "content": json.dumps({"initial_observation": initial}, ensure_ascii=False, separators=(",", ":"))}]


def concatenate_independent_skills(skills):
    if len(skills) != 20 or any(not isinstance(s, str) or not s.strip() for s in skills):
        raise ValueError("twenty complete independent skill texts are required")
    return "\n\n".join(f'<trajectory_skill index="{i}">\n{s}\n</trajectory_skill>' for i, s in enumerate(skills, 1))

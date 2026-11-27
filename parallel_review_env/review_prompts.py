"""PR01 English skill-learning prompts. Public records only; no model transport."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

from skill_experiments.induction_prompts import induction_system

PROFILE = "pr01_english_applicability_v2_format"
PROMPTS = Path(__file__).resolve().parent / "prompts" / PROFILE

RULE_OBJECTIVE = """Recover the applicability rule for each check A, B, C, D, E, and F from the recorded supplier-review attempts.
Relate the public application attributes to the first successful inspection of each check and its process reward. Infer which attributes matter and under which conditions each check is required.
The policy is fixed across applications. Each check's applicability depends on at most two of the five public attributes, not on identifiers, material quality, action order, or other checks' results.
Keep applicability, material validity, process completion, and final report correctness separate. A material defect can receive positive process reward; a correct request_changes decision can be a successful review.
A repeated inspection's zero reward is not evidence of inapplicability. An unperformed check is unobserved. Interpret a zero as negative applicability evidence only for a first successful inspection of that check on the current application.
Use valid inspection feedback from unsuccessful attempts as well as successful ones. Preserve zero-reward observations and repeated calls when they distinguish a rule, a repetition, or a budget failure. An isolated valid observation can disprove a general rule.
Use the inferred rules to select and complete the required checks for a new application, then submit a report containing only applicable checks, observed findings and evidence IDs, and the correct decision.
Ground each claim in the supplied records. Cite trajectory IDs and step numbers. When only one trajectory or limited evidence is supplied, state unresolved conditions rather than guessing a complete policy.
Write the reusable skill in English. Preserve exact tool names, field names, enum values, and evidence identifiers when referring to them."""

REVIEW_RULES = """PR01 is an interactive supplier-admission review task.
The initial observation gives the current application_id, supplier_name, profile, six material handles, and a tool-call budget.
The five public profile attributes and their values are:
- settlement_region: domestic or overseas
- settlement_channel: direct or platform
- data_access: none, anonymous, or personal
- onsite_service: false or true
- supplier_tier: standard or premium
Check meanings: A subject identity; B account ownership; C direct-settlement documents; D platform-payment authorization; E data-processing terms; F onsite personnel qualifications.
These names describe what checks inspect, not whether they are applicable. The policy is fixed within an instance. Each check may always apply, never apply, or depend on at most two of the five profile attributes.
All six checks are independently available from the initial state. No check supplies another check's input or changes any material. Checks may be performed in any order.
inspect(application_id, check_id) returns material facts, finding, and evidence_id. A successful call returns ok=true even when finding reports a defect. A material_handle is not an observed evidence_id.
In training, the first successful inspection of a required check earns 1; repeated, inapplicable, invalid, or wrong-application calls earn 0. Submission earns 0. An actual material defect does not cancel inspection credit. The maximum process score is application-specific.
At test time, process rewards, the required-check count, the applicable set, and terminal correctness are hidden. Do not plan to discover applicability from live test rewards.
submit_report(application_id, report) ends the episode. report has checks and decision; each checks entry has check_id, finding, and evidence_id. Include each applicable check once and use only findings and evidence from this episode's inspections.
Use decision=approve when every applicable material's finding is consistent; otherwise use decision=request_changes. Complete the other applicable checks even after finding a defect.
Extra inspections consume calls and receive no applicability credit. Listing an inapplicable check in the report is incorrect. A full process score alone does not establish a correct report, and accepted=true only acknowledges receipt.
Each episode allows 12 tool calls, including submission and invalid calls. The 12th call may submit; a 12th non-submission exhausts the budget."""

EXECUTION_INTERFACE = REVIEW_RULES + " Every final assistant turn must contain exactly one JSON tool call with tool and arguments."

TRAINING_CONTEXT = """
The records are synthetic action scripts replayed through a deterministic environment. They contain no native thinking or private reasoning. Different trajectories may revisit the same application in fresh, independent sessions; reward and repetition state reset for each trajectory.
The complete applicability policy is not supplied. During skill induction use only public training observations, not private author files, held-out test inputs or answers, or unrelated historical runs. At evaluation use the current application's public initial observation and tool feedback with the frozen learned skill."""

PUBLIC_INTERFACE = EXECUTION_INTERFACE + TRAINING_CONTEXT

INSPECTION_EVIDENCE = (
    "Keep observations from unsuccessful attempts and zero-reward inspections. "
    "Do not simulate unseen material results."
)
INDUCTION_CONTEXT = RULE_OBJECTIVE + "\n\n" + INSPECTION_EVIDENCE + "\n\n" + (
    "Include one applicability entry per check and a procedure for applying the rules and submitting the report. "
    "Group related evidence without dropping counterexamples. Application and evidence IDs identify specific "
    "observations. Do not copy application-specific IDs as reusable rules."
)

SEED = """---
name: pr01-parallel-review
description: Use learned applicability rules to complete an independent supplier review and submit an evidence-grounded report.
---

## Task interface

""" + PUBLIC_INTERFACE + "\n\n## Learning objective\n\n" + RULE_OBJECTIVE + "\n"

ANALYSIS_CONTEXT = """# Context You Will Receive
The record contains the public task interface, the initial application profile and material handles, the call budget, each exact tool action, its returned material facts and process feedback, and the terminal outcome.
The record is a synthetic script executed by the environment, not a model rollout. There is no private reasoning to recover.

# Required Workflow
1. Read the five application attributes. For each recorded inspect, verify the application target, whether execution succeeded, and whether this is the first successful inspection of that check in this trajectory.
2. Record the check, its material finding, its process reward, and what this establishes about applicability on this profile. Treat first valid zero-reward inspections separately from duplicates or failed calls. Keep unperformed checks unobserved.
3. Distinguish the material decision (approve/request_changes), accumulated process coverage, and task_success. Inspect the submitted report or the actual budget-exhaustion event without inventing a missing submission.
4. Extract reusable applicability evidence, contradicted hypotheses, and remaining uncertainty. Group the full attribute vector and all informative first-inspection labels into at most three memory items, so downstream stages retain both positive and negative evidence.
Cite the trajectory ID and step number for each observation. Do not replace a recorded action with the action you think should have happened.

# Evidence Constraints
Use only the supplied public record. Do not invent hidden applicability rules, unobserved findings, evidence IDs, intermediate outcomes, or the script author's reasoning.
Absence of an inspection is not a zero-reward observation. A terminal failure alone does not identify which unobserved check was required. Report such conclusions as inferences only when the supplied public constraints support them.
Do not remove an informative zero-reward inspection merely to produce a shorter successful path. Do not infer a required action order from a particular trajectory: all checks are independently executable.
When only a subset of profiles is observed, avoid turning profile-specific evidence into an unconditional rule. Preserve a single discriminating counterexample even if it is not frequent.
The final reusable skill will be applied to new applications without live process rewards.

"""

ANALYSIS_SUCCESS_USER = """Here is one complete successful PR01 supplier-review record. task_success=true is distinct from decision=approve.

<agent_log>
{agent_log}
</agent_log>

Please produce:
1. An Observed Applicability Evidence section that records the profile, informative inspected checks, material findings, first-inspection rewards, submitted checks and terminal outcome, with step citations.
2. At most 3 Success Memory Items in the exact format required by the system prompt. Put the reusable positive and negative evidence inside these items as well, because downstream evolution consumes the structured items.
Preserve useful observations from unnecessary inspections; do not reduce the record to a shortest action sequence."""

ANALYSIS_ERROR_USER = """Here is one complete unsuccessful PR01 supplier-review record. Valid observations within this unsuccessful attempt remain evidence of applicability and material behavior.

<agent_log>
{agent_log}
</agent_log>

Please produce:
1. Separately numbered failure-cause blocks for observed incomplete coverage, report errors, protocol errors, or actual budget exhaustion when supported by the record. If the record does not establish a mental assumption or which unobserved checks were required, state that limit.
2. At most 3 separately numbered failure-memory blocks. Preserve the profile and informative first-inspection reward evidence inside these blocks, including valid observations obtained before failure.

Start the first cause with the literal heading `# Failure Cause Item 1`. Start the first memory with `# Failure Memory Item 1`; use `# Failure Memory Item 2` for a second supported memory. Number each type separately from 1.
Every block must have the standalone headings `## Title`, `## Description`, `## Content`, in that order, with a non-empty value below each heading. Follow the system prompt's complete numbered example. Do not use plural collection headings, surround the output with code fences, or write an introductory summary.
Do not invent private reasoning or a corrected execution."""

TEST_SYSTEM = """Complete the current PR01 supplier review using the supplied public interface, observations, and any reference supplied with the initial observation.
Determine the applicable checks for this application's profile. Inspect the applicable materials, retain each returned finding and evidence_id, and submit a report containing only applicable checks.
Checks are independent and order is unrestricted. A material defect does not remove the need to complete the other applicable checks.
Each final assistant turn must be exactly one JSON object: {"tool":"inspect or submit_report","arguments":{...}}. Call only one tool per turn. Do not output multiple JSON calls, a list of planned calls, or a report before observing its evidence.
The budget is 12 calls including submission and invalid calls. Test feedback does not reveal process reward or correctness. accepted=true means the report was received, not that it is correct.
Use approve only if all applicable material findings are consistent; otherwise use request_changes. Do not treat an inapplicable material defect as grounds for request_changes.
Do not reuse findings or evidence IDs from training or another test application.

""" + EXECUTION_INTERFACE


def _read_template(name, prompt_dir=None):
    directory = PROMPTS if prompt_dir is None else Path(prompt_dir)
    return (directory / (name + ".txt")).read_text(encoding="utf-8")


def analysis_system(success, prompt_dir=None):
    heading = ("You are analyzing a recorded successful PR01 supplier-review attempt to recover reusable applicability rules."
               if success else "You are analyzing a recorded unsuccessful PR01 supplier-review attempt to recover reusable applicability rules.")
    if success:
        output = ("# Output Requirements\nFirst write an Observed Applicability Evidence section, not a pruned shortest path.\n"
                  "Keep the reusable attribute/reward observations inside the structured memory items as well.\n\n"
                  + _read_template("success_memory_schema", prompt_dir))
    else:
        output = ("# Output Requirements\nReport each evidence-backed execution/report failure as a separately numbered failure-cause block. "
                  "Use separately numbered failure-memory blocks to retain reusable applicability evidence, including valid inspections before failure. "
                  "Use at most 3 failure-memory blocks. Do not attribute an unrecorded belief to the script.\n\n"
                  + _read_template("error_memory_schema", prompt_dir))
    return heading + "\n\n" + RULE_OBJECTIVE + "\n\n" + ANALYSIS_CONTEXT + output + "\nWrite in English.\n"


def evolution_system(stage, prompt_dir=None):
    if stage not in ("map", "merge", "translation", "verification"):
        raise ValueError("unknown evolution stage")
    return _read_template(stage + "_system", prompt_dir)


def public_episodes(data):
    # Deliberately no manifest, private gold, identifiability certificate, or test reads.
    path = Path(data) / "public/training/trajectories.jsonl"
    episodes = [json.loads(line) for line in path.read_bytes().splitlines() if line.strip()]
    if len(episodes) != 20 or len({e["id"] for e in episodes}) != 20:
        raise ValueError("expected twenty distinct public PR01 trajectories")
    for episode in episodes:
        if set(episode) != {"id", "task_id", "source", "initial", "steps", "outcome"}:
            raise ValueError("unexpected fields in a public training record")
        if type(episode["outcome"]["task_success"]) is not bool:
            raise ValueError("task_success must be the recorded Boolean outcome")
        if any(set(row) != {"action", "observation"} for row in episode["steps"]):
            raise ValueError("expected exact observed actions and events")
    return episodes


def historical_instructions(episodes):
    """Return the public opening fields shared by all supplied training episodes."""
    if not episodes:
        raise ValueError("at least one public episode is required")
    common_keys = ("environment", "request", "tool_call_budget", "protocol")
    common = {k: deepcopy(episodes[0]["initial"][k]) for k in common_keys}
    if any(any(row["initial"][k] != common[k] for k in common_keys) for row in episodes):
        raise ValueError("episodes have different public initial instructions")
    return common


def review_skill_observation(initial):
    # Keep the public constraints from the historical protocol alongside the live case facts.
    return {**initial, "protocol": initial["protocol"].removeprefix("One JSON object per turn with tool and arguments. ")}


def render_log(episodes, *, include_reward_guide=True, for_skill_creation=False):
    """Full native action/feedback JSON; write repeated instructions once."""
    common = historical_instructions(episodes)
    if for_skill_creation:
        common = review_skill_observation(common)
    records = deepcopy(episodes)
    for row in records:
        row["initial"] = {k: v for k, v in row["initial"].items() if k not in common}
    instructions = ("Independent historical episodes; state resets between records. "
                    "Common initial instructions apply to every episode. ")
    if include_reward_guide:
        instructions += "Reward and outcome are retrospective scoring annotations, hidden during current execution. "
    payload = {"reading_instructions": instructions + "Each action and full tool response "
               "is recorded directly; no model reasoning is included."}
    if include_reward_guide:
        payload["step_reward_guide"] = (PROMPTS.parent / "training_rewards.txt").read_text(encoding="utf-8").strip()
    payload.update(common_initial_instructions=common, trajectories=records)
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


def induction_messages(data, ident=None):
    episodes = public_episodes(data)
    if ident is not None:
        episodes = [e for e in episodes if e["id"] == ident]
        if len(episodes) != 1:
            raise ValueError("unknown trajectory ID")
    return [{"role": "system", "content": induction_system(REVIEW_RULES + "\n\n" + INDUCTION_CONTEXT, single=ident is not None)},
            {"role": "user", "content": render_log(episodes, for_skill_creation=True)}]


def analysis_messages(episode, prompt_dir=None):
    success = episode["outcome"]["task_success"]
    template = ANALYSIS_SUCCESS_USER if success else ANALYSIS_ERROR_USER
    return [{"role": "system", "content": analysis_system(success, prompt_dir)},
            {"role": "user", "content": template.replace("{agent_log}", render_log([episode]))}]

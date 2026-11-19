"""PR01 English skill-learning prompts. Public records only; no model transport."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import re

LEGACY_PROFILE = "pr01_english_applicability_v1"
PROFILE = "pr01_english_applicability_v2_format"
PROMPTS = Path(__file__).resolve().parent / "prompts" / PROFILE

RULE_OBJECTIVE = """Recover the applicability rule for each check A, B, C, D, E, F, X, and Y from the recorded supplier-review attempts.
Relate the public application attributes to the first successful inspection of each check and its process reward. A check may always apply, never apply, or apply conditionally. Test these alternatives against its labeled profiles; reject any contradicted by a valid first-inspection label. Treat all eight checks symmetrically; their names describe the material and do not identify the rule.
The policy is fixed across applications. Each check's applicability depends on at most two of the five public attributes, not on identifiers, material quality, action order, or other checks' results.
Keep applicability, material validity, process completion, and final report correctness separate. A material defect can receive positive process reward; a correct request_changes decision can be a successful review.
A repeated inspection's zero reward is not evidence of inapplicability. An unperformed check is unobserved. Interpret a zero as negative applicability evidence only for a first successful inspection of that check on the current application.
Use valid inspection feedback from unsuccessful attempts as well as successful ones. Preserve zero-reward observations and repeated calls when they distinguish a rule, a repetition, or a budget failure. An isolated valid observation can disprove a general rule.
Use the inferred rules to select and complete the required checks for a new application, then submit a report containing only applicable checks, observed findings and evidence IDs, and the correct decision.
Ground each claim in the supplied records. Cite trajectory IDs and step numbers. When only one trajectory or limited evidence is supplied, state unresolved conditions rather than guessing a complete policy.
Write the reusable skill in English. Preserve exact tool names, field names, enum values, and evidence identifiers when referring to them."""

PUBLIC_INTERFACE = """PR01 is an interactive supplier-admission review task.
The initial observation gives the current application_id, supplier_name, profile, eight material handles, and a tool-call budget.
The five public profile attributes and their values are:
- settlement_region: domestic or overseas
- settlement_channel: direct or platform
- data_access: none, anonymous, or personal
- onsite_service: false or true
- supplier_tier: standard or premium
Check meanings: A subject identity; B account ownership; C direct-settlement documents; D platform-payment authorization; E data-processing terms; F onsite personnel qualifications; X document layout; Y marketing brochure completeness.
These names describe what checks inspect, not whether they are applicable.
All eight checks are independently available from the initial state. No check supplies another check's input or changes any material. Checks may be performed in any order.
inspect(application_id, check_id) returns material facts, finding, and evidence_id. A successful call returns ok=true even when finding reports a defect. A material handle beginning MAT- is not an observed evidence_id.
In training, the first successful inspection of a required check earns 1; repeated, inapplicable, invalid, or wrong-application calls earn 0. Submission earns 0. An actual material defect does not cancel inspection credit. The maximum process score is application-specific.
At test time, process rewards, the required-check count, the applicable set, and terminal correctness are hidden. Do not plan to discover applicability from live test rewards.
submit_report(application_id, report) ends the episode. report has checks and decision; each checks entry has check_id, finding, and evidence_id. Include each applicable check once and use only findings and evidence from this episode's inspections.
Use decision=approve when every applicable material's finding is consistent; otherwise use decision=request_changes. Complete the other applicable checks even after finding a defect.
Extra inspections consume calls and receive no applicability credit. Listing an inapplicable check in the report is incorrect. A full process score alone does not establish a correct report, and accepted=true only acknowledges receipt.
Each episode allows 12 tool calls, including submission and invalid calls. The 12th call may submit; a 12th non-submission exhausts the budget. Every final assistant turn must contain exactly one JSON tool call with tool and arguments.
The records are synthetic action scripts replayed through a deterministic environment. They contain no native thinking or private reasoning. Different trajectories may revisit the same application in fresh, independent sessions; reward and repetition state reset for each trajectory.
The complete applicability policy is not supplied. During skill induction use only public training observations, not private author files, held-out test inputs or answers, or unrelated historical runs. At evaluation use the current application's public initial observation and tool feedback with the frozen learned skill."""

INDUCTION_SYSTEM = (
    "You are learning a reusable supplier-review skill from recorded PR01 tool interactions.\n\n"
    + RULE_OBJECTIVE
    + "\n\nReturn one concise Markdown skill, not a review of a particular supplier and not a tool call. "
      "Include an applicability entry for each check, a procedure for applying the rules and submitting a report, "
      "and any unresolved uncertainty. Group related evidence compactly without dropping counterexamples. "
      "Do not copy application-specific IDs as reusable rules or invent evidence that is absent from the input."
)

INDUCTION_USER_TEMPLATE = """Learn one reusable PR01 skill from the complete recorded attempt(s) below.
This request contains {trace_count} trajectory/trajectories. Use only these supplied records; another trajectory's evidence is not available unless it appears here. With one trajectory, retain its profile-specific labels; with multiple trajectories, compare them for each check and retain unresolved alternatives.
Keep observations from unsuccessful attempts and zero-reward inspections. Do not execute tools, simulate unseen material results, or answer a test application during skill induction.

<recorded_experience>
{agent_log}
</recorded_experience>

Return only the Markdown skill in English."""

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

ANALYSIS_ERROR_USER_V1 = """Here is one complete unsuccessful PR01 supplier-review record. Valid observations within this unsuccessful attempt remain evidence of applicability and material behavior.

<agent_log>
{agent_log}
</agent_log>

Please produce:
1. Failure Cause Items for observed incomplete coverage, report errors, protocol errors, or actual budget exhaustion when supported by the record. If the record does not establish a mental assumption or which unobserved checks were required, state that limit.
2. At most 3 Failure Memory Items in the exact format required by the system prompt. Preserve the profile and informative first-inspection reward evidence inside the items, including valid observations obtained before failure.
Do not invent private reasoning or a corrected execution."""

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

TEST_SYSTEM = """Complete the current PR01 supplier review using the supplied public interface, observations, and any learned skill included below.
Determine the applicable checks for this application's profile. Inspect the applicable materials, retain each returned finding and evidence_id, and submit a report containing only applicable checks.
Checks are independent and order is unrestricted. A material defect does not remove the need to complete the other applicable checks.
Each final assistant turn must be exactly one JSON object: {"tool":"inspect or submit_report","arguments":{...}}. Call only one tool per turn. Do not output multiple JSON calls, a list of planned calls, or a report before observing its evidence.
The budget is 12 calls including submission and invalid calls. Test feedback does not reveal process reward or correctness. accepted=true means the report was received, not that it is correct.
Use approve only if all applicable material findings are consistent; otherwise use request_changes. Do not treat an inapplicable material defect as grounds for request_changes.
Do not reuse findings or evidence IDs from training or another test application.

""" + PUBLIC_INTERFACE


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
        output = ("# Output Requirements\nUse Failure Cause Items for evidence-backed execution/report failures. "
                  "Use Failure Memory Items to retain reusable applicability evidence, including valid inspections before failure. "
                  "Use at most 3 Failure Memory Items. Do not attribute an unrecorded belief to the script.\n\n"
                  + _read_template("error_memory_schema", prompt_dir))
        if (PROMPTS if prompt_dir is None else Path(prompt_dir)).name != LEGACY_PROFILE:
            output = ("# Output Requirements\nReport each evidence-backed execution/report failure as a separately numbered failure-cause block. "
                      "Use separately numbered failure-memory blocks to retain reusable applicability evidence, including valid inspections before failure. "
                      "Use at most 3 failure-memory blocks. Do not attribute an unrecorded belief to the script.\n\n"
                      + _read_template("error_memory_schema", prompt_dir))
    return heading + "\n\n" + RULE_OBJECTIVE + "\n\n" + ANALYSIS_CONTEXT + output + "\nWrite in English.\n"


def evolution_system(stage, prompt_dir=None):
    if stage not in ("map", "merge", "translation", "verification"):
        raise ValueError("unknown evolution stage")
    return _read_template(stage + "_system", prompt_dir)


def adapt_reference_evolution(text):
    """Adapt supplied P01 prompt bodies; preserve patch algorithms and output schemas."""
    if not text.startswith("# P01 learning objective\n\n"):
        raise ValueError("expected the supplied P01 English reference prompt")
    text = "You are " + text.split("\n\nYou are ", 1)[1]
    if "## What is a Skill" in text:
        _, rest = text.split("## What is a Skill", 1)
        text = ("You are a skill editor for PR01 supplier-review applicability learning. "
                "Refine the skill folder into an evidence-grounded applicability policy and review procedure. "
                "Keep it centered on selecting required independent checks for a new application and submitting an accurate report.\n\n"
                "## What is a Skill" + rest)
    replacements = {
        '"Describe the rule carefully"': '"Describe applicability carefully"',
        "Specify the affected cells and observed trigger conditions, then check the candidate rule against the cited transitions":
            "State the profile condition for a check, then compare the candidate rule with cited first-successful-inspection rewards",
        "Check a proposed transition rule against the recorded before/action/after triples":
            "Check a proposed applicability condition against the recorded profiles and first-valid-inspection rewards",
        "transition-rule-evidence.md": "applicability-evidence.md",
        "**Low freedom** (exact scripts, few parameters)": "**Low freedom** (exact applicability predicates and report schemas)",
        "when repeated failures disappear only with a precise sequence":
            "when repeated failures disappear only with a precise applicability condition or tool schema",
        "Incorrect State-Transition Hypothesis": "Incorrect Applicability Hypothesis",
        "Agents omit observed cell changes -> require checking the complete predicted board against the cited observation":
            "Agents confuse material defects with applicability -> compare each candidate condition against the cited profile and valid process feedback",
    }
    for before, after in replacements.items():
        text = text.replace(before, after)
    if re.search(r"\bP01\b|puzzle|glyph|next_state|before-board|after-board|spreadsheet|openpyxl|worksheet|workbook|recalc\.py|formula|state.transition|\bcells?\b", text, re.I):
        raise ValueError("unadapted reference-domain terminology remains")
    return "# PR01 learning objective\n\n" + RULE_OBJECTIVE + "\n\n" + text.rstrip() + "\n"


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


def render_log(episodes):
    """Lossless shared-record wrapper; no observations are pruned or summarized."""
    return json.dumps({"environment": "PR01", "public_task_interface": PUBLIC_INTERFACE,
                       "record_provenance": "Synthetic scripts replayed by the environment; no native thinking is present.",
                       "recorded_experience": encode_records(episodes)}, ensure_ascii=False, separators=(",", ":"))


def encode_records(episodes):
    """Factor identical JSON values, preserving every original field and value."""
    if not episodes:
        raise ValueError("at least one complete record is required")
    shared = {key: deepcopy(value) for key, value in episodes[0]["initial"].items()
              if all(e["initial"].get(key) == value and key in e["initial"] for e in episodes)}
    initial_records, observations, initial_ids, observation_ids, records = {}, {}, {}, {}, []

    def intern(value, values, indices, prefix):
        key = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        if key not in indices:
            ident = prefix + str(len(values) + 1)
            indices[key] = ident
            values[ident] = deepcopy(value)
        return indices[key]

    for episode in episodes:
        record = deepcopy(episode)
        specific = {key: value for key, value in record.pop("initial").items() if key not in shared}
        record["initial_ref"] = intern(specific, initial_records, initial_ids, "I")
        application_ids = [row["action"]["arguments"].get("application_id") for row in record["steps"]]
        defaults = {"application_id": application_ids[0]} if application_ids and all(
            ident is not None and ident == application_ids[0] for ident in application_ids) else {}
        record["action_argument_defaults"] = defaults
        for row in record["steps"]:
            for field in defaults:
                del row["action"]["arguments"][field]
            event = row["observation"]
            observed = event.pop("observation")
            event["observation_ref"] = intern(observed, observations, observation_ids, "O")
        records.append(record)
    encoded = {
        "format": "pr01_lossless_shared_records_v1",
        "reading_instructions": (
            "These are complete recorded trajectories with identical JSON values stored once. "
            "For each trajectory, reconstruct initial by combining shared_initial with initial_records[initial_ref]. "
            "Restore each action's arguments by adding that trajectory's action_argument_defaults to its recorded arguments. "
            "For each step, the event's original observation field is observation_records[observation_ref]; "
            "all other event fields and action fields remain at that step. "
            "Look up referenced material facts/findings in this document when interpreting a step. "
            "References are document lookups, not extra tool calls. Initial/reward state resets per trajectory. "
            "No action, observation, reward, outcome or original value has been removed or corrected."
        ),
        "shared_initial": shared, "initial_records": initial_records,
        "observation_records": observations, "trajectories": records,
    }
    if decode_records(encoded) != episodes:
        raise ValueError("shared-record encoding changed a public observation")
    return encoded


def decode_records(encoded):
    if encoded["format"] != "pr01_lossless_shared_records_v1":
        raise ValueError("unknown record encoding")
    episodes = deepcopy(encoded["trajectories"])
    for episode in episodes:
        episode["initial"] = {**deepcopy(encoded["shared_initial"]),
                              **deepcopy(encoded["initial_records"][episode.pop("initial_ref")])}
        defaults = episode.pop("action_argument_defaults")
        for row in episode["steps"]:
            row["action"]["arguments"] = {**deepcopy(defaults), **row["action"]["arguments"]}
            event = row["observation"]
            event["observation"] = deepcopy(encoded["observation_records"][event.pop("observation_ref")])
    return episodes


def induction_messages(data, ident=None):
    episodes = public_episodes(data)
    if ident is not None:
        episodes = [e for e in episodes if e["id"] == ident]
        if len(episodes) != 1:
            raise ValueError("unknown trajectory ID")
    user = INDUCTION_USER_TEMPLATE.replace("{trace_count}", str(len(episodes))).replace("{agent_log}", render_log(episodes))
    return [{"role": "system", "content": INDUCTION_SYSTEM}, {"role": "user", "content": user}]


def analysis_messages(episode, prompt_dir=None):
    success = episode["outcome"]["task_success"]
    legacy = (PROMPTS if prompt_dir is None else Path(prompt_dir)).name == LEGACY_PROFILE
    template = ANALYSIS_SUCCESS_USER if success else (ANALYSIS_ERROR_USER_V1 if legacy else ANALYSIS_ERROR_USER)
    return [{"role": "system", "content": analysis_system(success, prompt_dir)},
            {"role": "user", "content": template.replace("{agent_log}", render_log([episode]))}]


def concatenate_independent_skills(skills):
    """Twenty complete first outputs, verbatim, without summarizing or merging."""
    if len(skills) != 20 or any(not isinstance(s, str) or not s.strip() for s in skills):
        raise ValueError("all twenty complete skills are required")
    return "\n\n".join(f"<trajectory_skill index=\"{i}\">\n{s}\n</trajectory_skill>" for i, s in enumerate(skills, 1))


def execution_messages(data, ident, skill=None):
    # Only this evaluation builder reads a public test question; induction never does.
    questions = [json.loads(line) for line in (Path(data) / "public/test/questions.jsonl").read_bytes().splitlines()]
    question = next((q for q in questions if q["id"] == ident), None)
    if question is None:
        raise ValueError("unknown test question")
    tools = json.loads((Path(data) / "public/tools.json").read_bytes())
    context = ("\n\nNo learned skill or historical examples are supplied.\n" if skill is None else
               "\n\nUse the following learned skill. Its text is supplied verbatim.\n<learned_skill>\n" + skill + "\n</learned_skill>\n")
    return [{"role": "system", "content": TEST_SYSTEM + context},
            {"role": "user", "content": json.dumps({"initial_observation": deepcopy(question["initial"]), "tools": tools},
                                                      ensure_ascii=False, separators=(",", ":"))}]

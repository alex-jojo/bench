"""SkillOpt prompts shared by the offline benchmark environments."""
import json


HISTORY_NOTE = (
    "These are fixed, synthetic training histories from one instance. The reader gets the skill "
    "and public instructions for a new case in this same instance, without the histories. "
    "Write skill edits in English. Keep case IDs and individual answers out of the skill."
)

_ANALYSIS = {
    "analyst_error": (
        "Read each failed trajectory. Extract reliable transitions, accepted steps and partial "
        "rewards even if the final submission failed. Identify exactly what each rejection "
        "rules out. A wrong label excludes that label for those facts. A failed sequence alone "
        "does not identify the faulty step, a missing prerequisite or a correct alternative."
    ),
    "analyst_success": (
        "Read each successful trajectory. Extract the accepted outcome under its exact conditions "
        "and the observed effects of individual steps. Compare successes with different inputs "
        "to isolate which conditions change an outcome. Success alone does not make every step, "
        "input or ordering necessary."
    ),
}

_RULES = """Extract concrete rules for this instance. Use the actual names, IDs, values and operators from the task.
Write each rule in the skill as observable conditions -> exact decision or effect. Use the relevant form:
- Ordered decisions: give the fact expressions, their precedence, resulting labels and default where established.
- Selection: give each option ID, its inclusion or exclusion conditions and any quantity constraints.
- Dependencies: name the operation, required inputs, produced outputs and acceptance conditions for each target.
- State transitions: specify the action or symbol, prior values, affected positions, new values and what stays unchanged.

Compare all supplied evidence. Check each claim against counterexamples. Keep a specific constraint even
when a single observation establishes it. Distinguish a sufficient condition from a necessary one.
Where evidence is incomplete, write the narrowest supported statement and leave unknown entries open.
Replace reminders like "check prerequisites" or "consult the rule table" with the dependencies or table
entries themselves. Omit advice that only repeats public instructions."""


def edit_instructions(current_skill):
    scope = ("Only the document under 'Current Skill' is editable. The historical task prompts, "
             "observations, actions and feedback are read-only evidence. Leave text between "
             "<!-- SLOW_UPDATE_START --> and <!-- SLOW_UPDATE_END --> untouched. ")
    if not current_skill.strip():
        return scope + ("Current Skill is empty. Create the first draft using only append edits. "
                        "Omit the target field. An empty edits array is valid if the evidence warrants no addition.")
    return scope + ("Use append for new text. For insert_after, replace or delete, copy the exact "
                    "target text from the current skill document.")


def analyst_prompt(name, current_skill):
    examples = [{"op": "append", "content": "<new Markdown rule>"}]
    if current_skill.strip():
        examples.extend([
            {"op": "insert_after", "target": "<exact text>", "content": "<new rule>"},
            {"op": "replace", "target": "<exact text>", "content": "<corrected rule>"},
            {"op": "delete", "target": "<exact text>"},
        ])
    summary = ('"failure_summary": [{"failure_type":"<type>","count":<integer>,"description":"<constraint>"}]'
               if name == "analyst_error" else '"success_patterns": ["<supported rule>"]')
    return f"""You are a rule analyst for a single benchmark instance.
{_ANALYSIS[name]}

{_RULES}

{edit_instructions(current_skill)}
Make at most L edits. Group related rules in one edit when needed. Correct contradicted text and skip
duplicates. In patch.reasoning, cite the observed conditions and feedback supporting the edits, including
counterexamples that limit their scope. Put the rules themselves in the edit content.
Return only a valid JSON object using the following structure. Choose only the operations needed.
{{
  "batch_size": <number of trajectories>,
  {summary},
  "patch": {{
    "reasoning": "<brief evidence for each rule>",
    "edits": {json.dumps(examples)}
  }}
}}"""


_MERGE = {
    "merge_failure": (
        "Merge patches from failed trajectories. Preserve observed step effects and exclusions. "
        "Never turn an unsuccessful submission into a ban on every step or option it contains."
    ),
    "merge_success": (
        "Merge patches from successful trajectories. Preserve differences in conditions and outcomes. "
        "Keep a witnessed combination distinct from a claim that its components are always required."
    ),
    "merge_final": (
        "Merge the failure and success groups into one internally consistent patch. "
        "Use both groups as evidence. Neither source has automatic priority. "
        "Check that no retained rule contradicts a confirmed outcome or an explicit exclusion."
    ),
}


def merge_prompt(name, current_skill, public_rules):
    source = {"merge_failure": "failure", "merge_success": "success", "merge_final": "failure|success"}[name]
    return f"""You are merging concrete rules for this instance. The reader will have no histories.
{_MERGE[name]}

Use the supplied patches, their evidence summaries, Current Skill and the public instructions below.
Preserve exact names, conditions, values, precedence, outcomes and exceptions, even from a single patch.
Combine equivalent rules and group related entries into compact tables. Keep distinct conditions separate.
If claims disagree, compare the observations cited for each. Narrow or remove a claim contradicted by
a counterexample. If the conflict cannot be resolved, keep only what the evidence establishes.
Do not invent a tie-breaker or leave incompatible instructions in the skill. Keep the concrete rule
in the edit content, never just a reminder to look it up. Omit restatements of public instructions.
Carry the supporting evidence and exceptions forward in reasoning for the next merge.
Treat support_count as metadata. It can reflect batch size and cannot settle a conflict.
{edit_instructions(current_skill)}
Avoid overlapping edit targets. Return only a valid JSON object with reasoning and edits at the top level.
For each edit include its op, content unless deleting, target unless appending, integer support_count
and source_type ({source}). Preserve the source and support of the retained edits.
{{"reasoning":"<evidence and conflict resolution>","edits":[<edits>]}}

## Public task instructions
{public_rules}"""


def ranking_prompt(public_rules):
    return f"""Select the requested number of edits for new cases in this same instance.
Prioritize concrete rules that supply missing decisions, dependencies or transitions and correct
contradictions in Current Skill. Preserve conditions and exceptions needed to apply a rule.
Keep complementary edits and avoid duplicates or reminders to consult unavailable histories.
A precise rule supported by one observation can be decisive. Support counts alone do not determine value.
Return only a valid JSON object with reasoning and selected_indices in priority order.
{{"reasoning":"<brief justification>","selected_indices":[<0-based indices>]}}

## Public task instructions
{public_rules}"""

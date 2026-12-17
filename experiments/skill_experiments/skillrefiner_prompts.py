"""Benchmark prompts for the pinned SkillRefiner proposal, evidence gate and merge."""
from contextlib import contextmanager
import json
from unittest.mock import patch


LEGACY_PROFILE = "instance_rules_v1"
PROFILE = "instance_rules_v2"
INSTANCE_PROFILES = (LEGACY_PROFILE, PROFILE)
UPSTREAM = "upstream"

# A valid JSON example shows the boundary between the JSON envelope and the Markdown document.
_MERGE_FORMAT = r"""Return exactly one English JSON object with four unique keys. No comments or outer code fence.
The value of proposed_content must be a single nonempty JSON string containing the entire revised
Markdown skill. Start the string with the original YAML front matter including both --- lines.
Continue with Markdown headings and concrete rules. Never use an object or array for proposed_content.
Encode line breaks as \n and escape double quotes inside the string as \". Use a number for confidence
between 0 and 1. Check that the character after "proposed_content": and any spaces is a double quote.
Example of the format only (replace the example text with the complete skill and evidence)
{"proposed_content":"---\nname: example\ndescription: Example task\n---\n# Task\n\n## Rules\n- When a condition holds, take the specified action.","rationale":"Brief evidence for the revision.","key_observations":["Trace ID and constraint"],"confidence":0.8}"""

_GUIDANCE = {
    "boolean": (
        "Keep the observed facts, submitted label and correctness together. Correct feedback confirms "
        "that label for those facts. Incorrect feedback excludes only that label for those facts. "
        "Use the public condition grammar. Track ordered conditions, exact labels and the default. "
        "Check fact and label usage. Infer the default from evidence, never from label rank."
    ),
    "state_prediction": (
        "Every observed before/action/after transition is evidence even in a failed attempt. Group "
        "by action and pre-action case. Specify the full effect, including simultaneous changes, "
        "unchanged elements, boundaries and no-ops. Check each effect against the recorded after-state."
    ),
    "multi_select": (
        "Derive a condition for each item, check, section or device ID. Distinguish required, excluded "
        "and untested cases. Interpret step rewards using the public rules, including initial state "
        "and repeated actions. A failed submission can contain correct actions. Check overlapping "
        "conditions for conflicting decisions about the same ID."
    ),
    "dependency": (
        "Distinguish starting stock, successful operations, rejected operations and terminal acceptance. "
        "Give exact tool inputs and outputs, prerequisites and acceptance requirements by target. "
        "A successful order shows one feasible path. It cannot alone prove that an inspection, "
        "ordering or intermediate operation is mandatory. Check for paths that skip it."
    ),
}


def family_for(adapter, instance):
    # The railway and the ledger share the R prefix.
    family = getattr(adapter, "family", None)
    if family in _GUIDANCE:
        return family
    if (getattr(adapter, "skill_schema", "") or "").startswith("state_prediction/"):
        return "state_prediction"
    if instance.startswith(("MX", "CO", "HT", "OD")):
        return "boolean"
    if instance.startswith(("GB", "PR", "MR", "OL")):
        return "multi_select"
    if instance.startswith(("P", "TK", "Q")):
        return "state_prediction"
    if instance.startswith(("W", "CU", "FP", "R")):
        return "dependency"
    raise ValueError(f"Unknown SkillRefiner family for {instance}")


class InstancePrompts:
    def __init__(self, family, summaries, *, profile=PROFILE):
        if profile not in INSTANCE_PROFILES:
            raise ValueError(f"Unknown SkillRefiner prompt profile: {profile}")
        self.profile = profile
        self.guidance = _GUIDANCE[family]
        self.summaries = summaries

    def positive(self, skill_content, cluster_id, n, summaries_block):
        return self._proposal(skill_content, cluster_id, n, summaries_block, success=True)

    def negative(self, skill_content, cluster_id, n, summaries_block):
        return self._proposal(skill_content, cluster_id, n, summaries_block, success=False)

    def _proposal(self, skill, cluster_id, n, evidence, *, success):
        if success:
            field = "reinforce"
            focus = ("The episodes succeeded. Identify supported decisions and their conditions. "
                     "Separate recurring evidence from incidental choices in a successful trace.")
        else:
            field = "soften"
            focus = ("The episodes failed. Identify exactly which claim the evidence rules out or "
                     "narrows. Preserve valid steps and positive evidence in suggested_edit. "
                     "Leave soften empty when no specific claim can be excluded. Never infer a cause "
                     "from terminal failure alone.")
        return f"""Infer concrete rules for this instance from cluster {cluster_id} ({n} histories).
{focus}
{self.guidance}

Current skill
{skill}

Training summaries
{evidence}

Compare observations across histories. Separate observations from guesses in summaries. State what
changes the decision and what remains unresolved. Keep single-case constraints within their observed
scope. Do not complete unsupported branches. Cite trace IDs and the relevant facts or effects. Put the actual
condition and outcome, exclusion or exception in suggested_edit. Omit generic advice.
Return one English JSON object without a Markdown wrapper.
{{"theme":"<decision and scope>", "{field}":["<claim with evidence>"], "suggested_edit":"<specific rule or constraint with evidence>"}}"""

    def audit(self, cluster_id, proposal, summaries_block):
        return f"""Check the evidence for the proposed edit from cluster {cluster_id}.
{self.guidance}
The terminal outcome is failure. A supported edit may retain valid observations or narrow a claim
without identifying a cause of failure. Check the scope of every claim against the cited evidence.
Reject invented causes, unsupported prohibitions, contradicted claims and generic reminders.

Theme: {proposal.theme}
Claims to narrow: {json.dumps(proposal.soften, ensure_ascii=False)}
Proposed edit: {proposal.suggested_edit}
Training summaries
{summaries_block}

Return one English JSON object. Use a JSON boolean for supported.
{{"supported":true/false, "reason":"<cite the decisive observation or gap>"}}"""

    def _observations(self):
        # Include even summaries outside retained clusters. Never read a rejected proposal as evidence.
        rows = []
        for path in sorted(self.summaries.glob("*/*/summary.json")):
            item = json.loads(path.read_bytes())
            evidence = item["observations"] or [f'Summary only: {item["summary"]}']
            rows.append(f'{item["trace_id"]} ({path.parent.parent.name}): ' + " | ".join(evidence))
        if not rows:
            raise ValueError("No training summaries available for the SkillRefiner merge")
        return "\n".join(rows)

    def merge(self, proposals, skill, *, total_traces):
        edits = "\n".join(
            f"Cluster {p.cluster_id} ({p.polarity}, {p.n_traces}/{p.cluster_size} shown) "
            f"{p.theme}\n{'Support' if p.polarity == 'positive' else 'Claims to narrow'}: "
            f"{p.reinforce or p.soften}\nEdit: {p.suggested_edit}"
            for p in proposals
        )
        current = skill.content
        if self.profile == PROFILE:
            current = f"```markdown\n{current}\n```"
        prompt = f"""Write a complete, self-contained skill for new cases in this instance.
{self.guidance}

Current skill
{current}

Candidate edits from clusters covering {total_traces} histories
{edits}

Observations from all available training summaries (positive and negative denote episode outcomes)
{self._observations()}

Check every candidate against all relevant observations. A trace can contradict an edit from its own
cluster. Resolve conflicts by comparing observable conditions and outcomes. Neither cluster size nor
episode polarity settles a disagreement. Narrow a rule when a counterexample exposes a missing
condition. Keep any remaining uncertainty local to the affected decision. Never invent a tie-breaker.

In proposed_content, cover each decision in the public task. Give the actual conditions and exact
actions, labels or effects. Explicitly mark any missing branch as unresolved. Include supported
exceptions, precedence and fallback where applicable. Verify that overlapping conditions yield one
consistent decision. Keep the public interface and required placeholders. Remove learning instructions,
generic reminders and references to unavailable histories. Put supporting trace IDs and conflict
resolutions in key_observations."""
        if self.profile == LEGACY_PROFILE:
            return prompt + """ Return one English JSON object without a Markdown wrapper.
{"proposed_content":"<full revised skill>", "rationale":"<brief evidence for changes>", "key_observations":["<trace and constraint>"], "confidence":<number from 0 to 1>}"""
        return prompt + "\n\n" + _MERGE_FORMAT


@contextmanager
def refinement_prompts(config, output_dir):
    """Swap only prompt builders inside the per-instance worker, including token-budget probes."""
    profile = config.get("refinement_prompt", UPSTREAM)
    if profile == UPSTREAM:
        yield
        return
    if profile not in INSTANCE_PROFILES:
        raise ValueError(f"Unknown SkillRefiner prompt profile: {profile}")
    from skill_refiner.merge import synthesize
    from skill_refiner.propose import polarity

    prompts = InstancePrompts(config["refinement_family"], output_dir / "summaries", profile=profile)
    with (patch.object(polarity, "_positive_cluster_prompt", prompts.positive),
          patch.object(polarity, "_negative_cluster_prompt", prompts.negative),
          patch.object(polarity, "_verify_prompt", prompts.audit),
          patch.object(synthesize, "_merge_prompt", prompts.merge)):
        yield

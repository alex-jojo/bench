"""The SkillRefiner response format for the benchmark's single-history induction prompts."""
PROFILE = "qwen_twenty_evidence_v1"
PROMPTS_FILE = "summary_prompts.json"
OUTPUT = ('Return one English JSON object with "summary" (a concise string describing the '
          'supported guidance and unresolved alternatives) and "observations" (an array of '
          'strings giving the supporting evidence requested above).')

# These are the output directives in the shared, Boolean and legacy mail baselines.
# The gift objective also embeds a Markdown directive inside the shared template.
MARKDOWN_DIRECTIVES = (
    "Return one concise English Markdown skill for future tasks in the same instance.",
    "Write one concise English Markdown skill for future cases in this instance.",
    "Return one concise, actionable Markdown skill.",
    "Return one concise Markdown skill in English.",
)


def from_single_baseline(messages):
    from .induction_prompts import SINGLE

    system, *history = messages
    content = system["content"]
    if (system["role"] != "system" or not history or history[0]["role"] != "user"
            or history[-1]["role"] != "user"
            or not (SINGLE in content or "This call contains exactly one training trajectory." in content)
            or not any(text in content for text in MARKDOWN_DIRECTIVES)):
        raise ValueError("Expected a qwen_twenty single-history induction prompt")
    for directive in MARKDOWN_DIRECTIVES:
        content = content.replace(directive + " ", "").replace(directive, "")
    content = content.replace("### Skill output", "### Summary output")
    content = content.replace("Write the skill without executing", "Write the summary without executing")
    return [{**system, "content": content.rstrip() + "\n\n" + OUTPUT}, *history]

"""Model instructions shared by Qwen skill induction across benchmark protocols."""


SINGLE = (
    "Extract a provisional skill from the supplied trajectory for this instance. "
    "State what the observations establish for the recorded conditions. Distinguish an "
    "untested possibility from one the evidence rules out in this case. A single example "
    "cannot establish an always or never rule. Preserve alternative explanations."
)
POOLED = (
    "Infer a reusable skill from the supplied trajectories for this instance. Compare "
    "observations across cases, combine partial evidence and check proposed rules against "
    "counterexamples. Preserve unresolved alternatives when several rules fit the records."
)


def induction_system(public_context, *, single, citation="Cite trajectory IDs and observations."):
    scope = SINGLE if single else POOLED
    return (
        f"{scope}\n\n### Public task context\n\n{public_context.strip()}\n\n"
        "### Skill output\n\nUse only this context and the supplied training evidence. Interpret "
        "intermediate observations and the terminal outcome according to the public feedback "
        "semantics. A failed episode can contain correct individual steps. Return one concise "
        "English Markdown skill for future tasks in the same instance. Describe the supported "
        f"rules, their applicability and any unresolved cases. {citation} "
        "Write the skill without executing a tool or answering a test question."
    )

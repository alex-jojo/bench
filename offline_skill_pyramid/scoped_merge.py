"""Apply a MERGE decision only to the skills named by the relation analyzer."""


def merge_skills(*, model, builder, working, group, decision_text, decision):
    from skill_pyramid.api import _build_skill_from_relation, _name_key

    requested = [name.strip() for name in decision.get("skills", "").split(",")]
    action = {
        "assignment": decision["assignment"], "relation_type": "MERGE",
        "skills": [skill.skill_name for skill in group], "requested": requested,
        "selected": [], "dropped": [], "changed": False,
    }

    def aliases(skill):
        return {_name_key(skill.skill_name), _name_key(skill.identifier())} - {""}

    selected = {}
    for name in requested:
        matches = [skill for skill in group if _name_key(name) in aliases(skill)]
        if len(matches) != 1:
            return {**action, "skipped": True, "reason": f"Missing, unknown or ambiguous MERGE skill: {name!r}"}
        skill = matches[0]
        selected[skill.identifier()] = skill
    action["selected"] = list(selected)
    if len(selected) < 2:
        return {**action, "skipped": True, "reason": "MERGE requires at least two distinct skills"}

    merged = _build_skill_from_relation(
        model=model, builder=builder, decision_text=decision_text, group=list(selected.values()),
        fallback_name=decision.get("merged_skill") or "merged-skill",
        instruction="Output only one canonical merged skill and preserve all compatible useful details.",
    )
    result_names = aliases(merged)
    for ident, other in working.items():
        if ident not in selected and result_names & aliases(other):
            return {**action, "skipped": True, "reason": f"MERGE output collides with unselected skill: {ident}"}
    merged.metadata["merged_from"] = list(selected)
    for ident in selected:
        del working[ident]
    working[merged.identifier()] = merged
    return {**action, "generated": merged.skill_name, "dropped": list(selected), "changed": True}

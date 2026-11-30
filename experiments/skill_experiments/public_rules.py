"""Attach the environment's public rules without editing evidence or response contracts."""


def skill_rules(adapter, instance, records=None):
    """Resolve the public information shared by the instance's single-trajectory prompts."""
    from . import bool_protocol
    family = instance[:2]
    if family in bool_protocol.TASKS and getattr(adapter, "bool_protocol", True):
        rows = adapter.training(instance) if records is None else records
        return bool_protocol.training_context(family, rows)
    if family in ("GB", "MR", "OL", "PR") and getattr(adapter, "name", None) not in ("pr01", "pr01_legacy_eight"):
        from multi_select import learning_rules
        rows = adapter.training(instance) if records is None else records
        return learning_rules(instance, getattr(adapter, "protocol", None) or "interactive", rows)
    return adapter.public_rules(instance)


def with_public_rules(messages, rules):
    if not rules.strip():
        raise ValueError("Expected public task rules")
    first, *rest = messages
    if first["role"] == "system" and rules in first["content"]:
        return messages
    context = "Public rules of the benchmark task:\n\n" + rules
    if first["role"] == "system":
        heading = "### Public task context\n\n"
        if heading in first["content"]:
            content = first["content"].replace(heading, heading + rules + "\n\n", 1)
            return [{**first, "content": content}, *rest]
        # Put the stage instructions last: the model may be authoring a skill or ranking edits.
        return [{**first, "content": context + "\n\n" + first["content"]}, *rest]
    return [{"role": "system", "content": context}, *messages]

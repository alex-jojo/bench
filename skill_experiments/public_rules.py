"""Attach the environment's public rules without editing evidence or response contracts."""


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

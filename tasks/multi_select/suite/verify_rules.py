"""Interpret rendered Given Rules independently of the generators and graders."""


def selected_ids(text, catalog, profile):
    title, *lines = text.splitlines()
    assert title.startswith("Complete ") and title.endswith(":")
    facts = {key: str(value).lower() for key, value in profile.items()}
    selected = set()
    for key, line in zip(catalog, lines, strict=True):
        prefix = f"- {key}: "
        assert line.startswith(prefix), line
        condition = line[len(prefix):]
        if condition in ("always", "never"):
            applies = condition == "always"
        else:
            assert condition.startswith("when "), line
            alternatives = []
            for group in condition.removeprefix("when ").split(" or "):
                matches = []
                for term in group.split(" and "):
                    field, value = term.split("=")
                    if isinstance(profile[field], bool):
                        assert value in ("true", "false"), term
                    matches.append(facts[field] == value)
                alternatives.append(all(matches))
            applies = any(alternatives)
        if applies:
            selected.add(key)
    return selected

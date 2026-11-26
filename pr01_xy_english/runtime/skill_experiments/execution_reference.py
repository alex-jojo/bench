"""Attach evaluation evidence to the first user observation without changing the answer protocol."""


def with_reference(observation, kind, content):
    if kind == "none" and not content:
        return dict(observation)
    if kind not in ("skill", "experiences", "rules") or not isinstance(content, str) or not content.strip():
        raise ValueError("Expected a reference kind and nonempty text")
    return {**observation, "reference_context": {"kind": kind, "content": content}}

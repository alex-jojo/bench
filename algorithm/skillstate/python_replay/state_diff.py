"""Compare observed JSON state. Paths use RFC 6901 JSON Pointers."""
import json


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def child(path, key):
    return path + "/" + str(key).replace("~", "~0").replace("/", "~1")


def diff(before, after, *, types=None, before_complete=False, after_complete=False):
    """Compare snapshots. A complete enclosing object can establish key absence.

    Types map pointers to 'set', 'sequence', or 'bits'. Other arrays are ordered.
    Completeness applies to supplied snapshots, never to an unreported snapshot.
    """
    types = types or {}
    entries = []

    def emit(path, op, **values):
        entries.append({"path": path, "op": op, **values})

    def visit(path, old, new):
        kind = types.get(path)
        if kind == "set":
            if not isinstance(old, list) or not isinstance(new, list):
                raise ValueError(f"Expected arrays at set path {path}")
            left = {canonical(v): v for v in old}
            right = {canonical(v): v for v in new}
            for k in sorted(left.keys() - right.keys()):
                emit(path, "removed", before=left[k])
            for k in sorted(right.keys() - left.keys()):
                emit(path, "added", after=right[k])
            if left.keys() == right.keys():
                emit(path, "unchanged")
        elif isinstance(old, dict) and isinstance(new, dict):
            if not old and not new:
                emit(path, "unchanged")
            for k in sorted(old.keys() | new.keys()):
                p = child(path, k)
                if k not in old:
                    emit(p, "added" if before_complete else "missing_before", after=new[k])
                elif k not in new:
                    emit(p, "removed" if after_complete else "missing_after", before=old[k])
                else:
                    visit(p, old[k], new[k])
        elif kind == "bits" or isinstance(old, list) and isinstance(new, list):
            if kind == "bits" and not (isinstance(old, str) and isinstance(new, str)
                                       and set(old + new) <= {"0", "1"}):
                raise ValueError(f"Expected bit strings at {path}")
            # Indices are zero-based. Preserve order and multiplicity.
            for i in range(max(len(old), len(new))):
                p = child(path, i)
                if i >= len(old):
                    emit(p, "added", after=new[i])
                elif i >= len(new):
                    emit(p, "removed", before=old[i])
                else:
                    visit(p, old[i], new[i])
            if not old and not new:
                emit(path, "unchanged")
        elif canonical(old) == canonical(new):
            emit(path, "unchanged")
        else:
            emit(path, "changed", before=old, after=new)

    visit("", before, after)
    return entries


def evidence_effect(row):
    """Retain comparable changes and missing scopes, omit unchanged state values."""
    effect = {}
    entries = row["state_diff"]
    if entries:
        changes = [e for e in entries if e["op"] in {"changed", "added", "removed"}]
        missing = [{"path": e["path"], "op": e["op"]} for e in entries if e["op"].startswith("missing_")]
        effect["state"] = {"kind": "state_diff", "changes": changes, "missing": missing,
                           "compared": len(missing) < len(entries)}
    for channel in ("observations", "feedback"):
        if row[channel]:
            effect[channel] = {"kind": channel, "value": row[channel]}
    return effect

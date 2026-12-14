"""Count recorded pre-action condition values across all members of a bucket."""
import json
from .task_effects import PUBLIC_SCHEMAS
from collections import Counter


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def flatten(obj, path=()):
    for name, value in obj.items():
        key = (*path, name)
        if isinstance(value, dict):
            yield from flatten(value, key)
        else:
            yield key, value


def support(bucket):
    rows = [dict(flatten(e["condition"])) for e in bucket["evidence"]]
    fields = []
    def add(label, values):
        counts = Counter(encode(v) for v in values if v is not None)
        fields.append({"field": label, "missing": len(rows) - sum(counts.values()),
                       "values": [{"value": json.loads(v), "count": count}
                                  for v, count in sorted(counts.items())]})

    public = bucket.get("schema") in PUBLIC_SCHEMAS
    for path in sorted(set().union(*(r.keys() for r in rows))):
        label = ".".join(path)
        values = [r.get(path) for r in rows]
        add(label, values)
        if any(isinstance(v, str) and "\n" in v for v in values):
            lines = [set(v.splitlines()) if isinstance(v, str) else None for v in values]
            for line in sorted({line for entry in lines if entry for line in entry if line.strip()}):
                add(f"{label} contains line {encode(line)}",
                    [line in entry if entry is not None else None for entry in lines])
        lists = [v for v in values if isinstance(v, list)]
        if lists:
            items = {encode(item) for v in lists for item in v}
            if "item" in bucket["event"]:
                items.add(encode(bucket["event"]["item"]))
            for item in sorted(items):
                add(f"{label} contains {item}", [
                    any(encode(x) == item for x in v) if isinstance(v, list) else None for v in values])
        pointer = "/" + "/".join(k.replace("~", "~0").replace("/", "~1") for k in path[1:])
        indexed = public and path[0] == "state" and (bucket["state_types"].get(pointer) == "bits"
                                                      or lists and bucket["state_types"].get(pointer) != "set")
        if indexed:
            sequences = [v if isinstance(v, (str, list)) else [] for v in values]
            for pos in range(max(map(len, sequences), default=0)):
                add(f"{label}[{pos}]", [v[pos] if pos < len(v) else None for v in sequences])
        elif not public and path == ("colors",):
            for pos in range(max((len(v) for v in values if isinstance(v, str)), default=0)):
                add(f"{label}[position {pos + 1}]", [
                    v[pos] if isinstance(v, str) and pos < len(v) else None for v in values])
    return {"members": len(rows), "fields": fields}

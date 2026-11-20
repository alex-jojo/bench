"""Materialize fields from nested export keys and bind actual dictionary records."""

from collections import Counter
from dataclasses import dataclass
from pathlib import Path


DATA = Path(__file__).resolve().parent / "data" / "grouped"
DIMS = ("period", "store", "account")


@dataclass
class Group:
    fields: tuple
    buckets: dict


def encode(rows, layout, tokens=None):
    layers = [(layer,) if isinstance(layer, str) else tuple(layer) for layer in layout]

    def collect(records, index):
        if index == len(layers):
            return [record["amount"] for record in records]
        fields = layers[index]
        buckets = {}
        for record in records:
            key = tuple(record[field] for field in fields)
            buckets.setdefault(key, []).append(record)
        return Group(fields, {key: collect(items, index + 1) for key, items in buckets.items()})

    records = [dict(zip((*DIMS, "amount"), row)) for row in rows]
    if tokens is not None:
        for record in records:
            record["account"] = tokens[record["account"]]
    return [({}, collect(records, 0))]


def expand(frontier, dim, decoder=None):
    if not all(isinstance(group, Group) and dim in group.fields for _, group in frontier):
        return None
    result = []
    for fields, group in frontier:
        index = group.fields.index(dim)
        remaining = group.fields[:index] + group.fields[index + 1:]
        by_value = {}
        for key, child in group.buckets.items():
            value = key[index]
            if dim == "account" and decoder is not None:
                if value not in decoder:
                    return None
                value = decoder[value]
            if remaining:
                rest = key[:index] + key[index + 1:]
                by_value.setdefault(value, Group(remaining, {})).buckets[rest] = child
            else:
                by_value[value] = child
        result.extend((fields | {dim: value}, child) for value, child in by_value.items())
    return result


def source_rows(frontier):
    if not all(isinstance(node, list) for _, node in frontier):
        return None
    return [(*(fields[d] for d in DIMS), amount)
            for fields, amounts in frontier for amount in amounts]


def projected_amounts(frontier, dim):
    def amounts(node):
        if isinstance(node, list):
            yield from node
        else:
            for child in node.buckets.values():
                yield from amounts(child)
    return sorted((fields[dim], amount) for fields, node in frontier for amount in amounts(node))


def totals(classified):
    result = Counter()
    for period, store, account, amount, line in classified:
        result[(period, store, line)] += amount
    return sorted((*group, amount) for group, amount in result.items())


def processing_rules(config, tools):
    layers, mode = config["layers"], config["dictionary"]
    if mode not in ("code_keyed", "token_keyed"):
        raise ValueError(f"Unknown account catalog format: {mode}")
    rules = {
        "index_accounts": {"requires_all": ["base_worksheet" if mode == "code_keyed" else "dictionary_attached"],
                           "produces": ["account_index"]},
        "load_dictionary": {"requires_all": ["account_index" if mode == "code_keyed" else "base_worksheet"],
                            "produces": ["dictionary_attached"]},
    }
    parents = ["base_worksheet"]
    for index, layer in enumerate(layers):
        outputs = []
        for dim in layer:
            name = "expand_" + dim
            output = tools[name]["produces"]
            produces = [output, "source_rows"] if index == len(layers) - 1 else [output]
            rules[name] = {"requires_all": parents, "produces": produces}
            outputs.append(output)
        parents = outputs
    rules["map_lines"] = {"requires_all": ["source_rows", "account_index", "dictionary_attached"], "produces": ["mapped_rows"]}
    rules["aggregate"] = {"requires_all": ["mapped_rows"], "produces": ["store_totals"]}
    return rules


def required_operations(rules, available, target):
    producers = {output: tool for tool, rule in rules.items() for output in rule["produces"]}
    needed = set()

    def require(output):
        if output in available:
            return
        tool = producers[output]
        if tool not in needed:
            needed.add(tool)
            for prerequisite in rules[tool]["requires_all"]:
                require(prerequisite)
    require(target)
    return needed

"""Validate rule-derived ownership examples against the benchmark path generator."""
from functools import lru_cache
from importlib import import_module
import re

# The source directory uses the released environment name, including its hyphen.
build = import_module("tasks.boolean.code-review-routing.source.build")
FEATURES = build.FEATURES
PATHS = tuple(build.path_for(bits) for bits in build.ROWS)


@lru_cache(None)
def owners(rule_text):
    lines = [line.split() for line in rule_text.splitlines() if line.strip().startswith(("/", "*"))]
    if not lines or lines[0][0] != "*":
        raise ValueError("CODEOWNERS must begin with the default rule")
    return {path: next(team for pattern, team in reversed(lines)
                       if build.matches(pattern.lstrip("/"), path)) for path in PATHS}


def validate_example(case, example):
    path = example["facts"]
    expected = owners(case["reference_rules"][0]["text"]).get(path)
    if expected is None:
        raise ValueError(f"{example['id']}: facts must be a legal benchmark path")
    if expected != example["expected_from_rule"]:
        raise ValueError(f"{example['id']}: last matching CODEOWNERS rule selects {expected} for {path}")


def validate_routing_features(skills, rows, findings, examples):
    # A reviewer can include a source description after the feature identifier.
    features = []
    for row in rows:
        name = re.match(r"^([a-f])\b", row["feature"].strip(), re.I)
        if name is None:
            raise ValueError("Identify each routing feature by its letter a through f")
        features.append((name[1].lower(), row))
    if {name for name, _ in features} != set(FEATURES):
        raise ValueError("Cover all six CODEOWNERS features a through f in feature_checks")
    mismatches = []
    for name, row in features:
        if row["status"] != "Mismatch":
            continue
        witness = row["witness"]
        eid = witness["example_id"]
        if eid not in findings[row["finding_id"]]["example_ids"]:
            raise ValueError("Feature witness must be linked to its definition finding")
        mismatches.append((name, examples[eid]["facts"], witness, row["skill_evidence"]))
    validate_mismatches(skills, mismatches)


def validate_mismatches(skills, mismatches):
    """Check distinguishing paths and suffix claims in either review format."""
    for name, path, witness, _ in mismatches:
        expected = bool(build.bits_from_path(path)[FEATURES.index(name)])
        opposite = not expected
        if witness["reference_value"] is not expected or witness["skill_value"] is not opposite:
            raise ValueError(f"Feature witness must give the correct opposite Boolean values for {path}")

    # For literal suffix definitions both predicates can be evaluated on the entire domain.
    suffix = r"\.[a-z0-9]+(?:\.[a-z0-9]+)*"
    declaration = rf"\bf\s*=\s*({suffix}(?:\s*/\s*{suffix})*)\s*(?=[,;\n]|\.(?:\s|$)|$)"
    for skill in skills:
        for match in re.finditer(declaration, skill["text"], re.I):
            endings = tuple(re.findall(suffix, match[1], re.I))
            different = {path for path in PATHS if path.endswith(endings) != path.endswith(".py")}
            if not different:
                continue
            if not any(
                name == "f" and path in different
                and any(e["id"] == skill["id"] and match[1] in e["quote"] for e in evidence)
                for name, path, _, evidence in mismatches
            ):
                raise ValueError(f"Compare the explicit suffix definition {match[0]!r} with the released f predicate on a distinguishing path")

"""The findings-only skill fidelity protocol and its evidence checks."""
from .codeowners import FEATURES, validate_example, validate_mismatches
from .prepare import HERE
from .validate import NAMES, VERDICTS, verify_quotes

PROTOCOL = "skill_fidelity_v3_lite_4d"
PROMPT = HERE / "ReviewPrompt_02_Final_Skill_Set_EN_v3_lite.txt"
EFFORT = "high"
FULL_PROMPT = HERE / "ReviewPrompt_02_Final_Skill_Set_EN_v3.txt"


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _sources(rows):
    _require(isinstance(rows, list), "Expected a source list")
    sources = {}
    for row in rows:
        _require(isinstance(row, dict) and _text(row.get("id")) and isinstance(row.get("text"), str),
                 "Expected source ID and text")
        _require(row["id"] not in sources, "Duplicate source ID")
        sources[row["id"]] = row["text"]
    return sources


def read_prompt():
    """Allow changes only between the output heading and the case placeholder."""
    original = FULL_PROMPT.read_bytes()
    prompt = PROMPT.read_bytes()
    for marker in (b"[Output]", b"[Case to review]", b"{{CASE_JSON}}"):
        _require(original.count(marker) == prompt.count(marker) == 1, "Invalid prompt markers")
    _require(prompt.partition(b"[Output]")[0] == original.partition(b"[Output]")[0]
             and prompt.partition(b"[Case to review]")[2] == original.partition(b"[Case to review]")[2],
             "Only the v3 output section may differ")
    return prompt


def prepare_case(case):
    """Check the original v3 input without changing any fields."""
    _require(set(case) == {"case_id", "requirements", "reference_rules", "final_skills"}
             and _text(case["case_id"]), "Unexpected reviewer input")
    req = case["requirements"]
    _require(req.get("review_protocol") == "skill_fidelity_v3", "Expected an original v3 input")
    _require(req.get("coverage_scope") in ("instance-wide", "task-specific"), "Invalid coverage scope")
    _sources(case["final_skills"])
    _sources(case["reference_rules"] + req["executor_visible_task_conventions"])
    return case


def _evidence(items, sources, optional=False, conflict=False):
    _require(isinstance(items, list) and (items or optional), "Missing key evidence")
    fields = {"id", "quote", "action"} if conflict else {"id", "quote"}
    for item in items:
        _require(isinstance(item, dict) and set(item) == fields and _text(item["id"]), "Invalid evidence fields")
    verify_quotes(items, sources)
    if conflict:
        _require(len(items) == 2 and len({item["quote"].strip() for item in items}) == 2,
                 "Quote two distinct skill instructions")
        _require(all(_text(item["action"]) for item in items)
                 and len({item["action"].strip().casefold() for item in items}) == 2,
                 "Specify two incompatible actions")


def validate_lite(case, review):
    """Validate the compact response before allowing any score or receipt."""
    prepare_case(case)
    _require(isinstance(review, dict) and set(review) == {"case_id", "dimensions", "findings"},
             "Return only case_id, dimensions and findings")
    _require(review["case_id"] == case["case_id"], "Wrong case ID")
    dims = review["dimensions"]
    _require(isinstance(dims, list) and len(dims) == len(NAMES), f"Expected {len(NAMES)} verdicts")
    for name, dim in zip(NAMES, dims):
        _require(isinstance(dim, dict) and set(dim) == {"name", "verdict"} and dim["name"] == name
                 and _text(dim["verdict"]) and dim["verdict"] in VERDICTS, f"Invalid verdict for {name}")

    req = case["requirements"]
    routing = "codeowners_domain" in req
    skills = _sources(case["final_skills"])
    references = _sources(case["reference_rules"] + req["executor_visible_task_conventions"])
    _require(isinstance(review["findings"], list), "Expected a findings array")
    found, mismatches = set(), []
    for idx, finding in enumerate(review["findings"], 1):
        base = {"label", "reason", "skill_evidence", "reference_evidence"}
        _require(isinstance(finding, dict) and base <= finding.keys() <= base | {"example", "feature"},
                 "Invalid finding fields")
        label = finding["label"]
        _require(label in NAMES and _text(finding["reason"]), "Invalid label or reason")
        found.add(label)
        conflict = label == "Unresolved conflict"
        _evidence(finding["skill_evidence"], skills, optional=label == "Incomplete coverage", conflict=conflict)
        _evidence(finding["reference_evidence"], references)
        if conflict or label == "Overgeneralization" or "feature" in finding or "example" in finding:
            example = finding.get("example")
            _require(isinstance(example, dict) and set(example) == {"facts", "expected_from_rule"}
                     and _text(example["facts"]), "A reachable example is required")
            expected = example["expected_from_rule"]
            _require(_text(expected) or (conflict and expected is None), "Specify the rule outcome")
            if routing:
                validate_example(case, {**example, "id": f"finding {idx}"})
        if "feature" in finding:
            feature = finding["feature"]
            _require(routing and label == "Incorrect claim" and isinstance(feature, dict)
                     and set(feature) == {"name", "reference_value", "skill_value"}
                     and feature["name"] in tuple(FEATURES), "Invalid routing feature witness")
            mismatches.append((feature["name"], example["facts"], feature, finding["skill_evidence"]))
    if routing:
        validate_mismatches(case["final_skills"], mismatches)
    _require(found == {d["name"] for d in dims if d["verdict"] == "Found"},
             "Found verdicts must correspond exactly to supported findings")


def score(case, review):
    validate_lite(case, review)
    verdicts = [d["verdict"] for d in review["dimensions"]]
    if set(verdicts) <= {"Found", "Not found in this review"}:
        return verdicts.count("Not found in this review")
    return None

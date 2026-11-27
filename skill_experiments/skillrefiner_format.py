"""Validate the completed response at each recorded SkillRefiner stage."""
import json
from pathlib import Path
import re

CLUSTER_FORMAT_PROTOCOL = "upstream_skillrefiner_cluster_format_v5"
REJECTION_EFFECT = {"summary": "summary_skipped", "proposal": "proposal_skipped",
                    "audit": "proposal_kept_unverified", "merge": "extraction_failed"}


def refinement_summary(folder):
    """Read the selected attempt's v5 receipt for a new evaluation."""
    path = Path(folder) / "FROZEN.json"
    receipt = json.loads(path.read_bytes())
    if receipt.get("protocol") != CLUSTER_FORMAT_PROTOCOL:
        raise ValueError(f"Expected {CLUSTER_FORMAT_PROTOCOL} in {path}")
    counts = receipt.get("format_counts", {})
    if set(counts) != set(REJECTION_EFFECT) or any(
        not isinstance(stage, dict) or set(stage) != {"valid", "repaired", "rejected"}
        or any(type(n) is not int or n < 0 for n in stage.values()) for stage in counts.values()
    ):
        raise ValueError(f"Invalid refinement counts in {path}")
    status = "partial" if any(stage["rejected"] for stage in counts.values()) else "complete"
    if receipt.get("format_status") != status:
        raise ValueError(f"Inconsistent refinement status in {path}")
    return {"skillrefiner_protocol": CLUSTER_FORMAT_PROTOCOL, "refinement_format_status": status}


def refinement_rollup(results, instances, filename):
    """Report refinement quality independently of the scheduler's scoring status."""
    statuses = {}
    for instance in sorted(instances):
        path = Path(results) / instance / "skillrefiner" / filename
        summary = json.loads(path.read_bytes())
        status = summary.get("refinement_format_status")
        if summary.get("skillrefiner_protocol") != CLUSTER_FORMAT_PROTOCOL or status not in ("complete", "partial"):
            raise ValueError(f"Missing v5 refinement status in {path}")
        statuses[instance] = status
    return {"skillrefiner_protocol": CLUSTER_FORMAT_PROTOCOL, "refinement_format_status": statuses,
            "partial_format_instances": [iid for iid, status in statuses.items() if status == "partial"]}


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError("Duplicate JSON key")
        fields[key] = value
    return fields


def reject_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def format_response(stage, final, closed, finish, *, polarity=None):
    """Return strict JSON and its audit status. Raise ValueError for unusable evidence."""
    if not closed or finish != "stop":
        raise ValueError("Incomplete model response")
    text = final.strip()
    if text.startswith("```"):
        lines = text.split("\n", 1)
        if len(lines) != 2 or lines[0].strip().lower() not in ("```", "```json"):
            raise ValueError("Invalid JSON fence")
        text = lines[1].strip().removesuffix("```").strip()
    status = "valid"
    if stage in ("proposal", "audit", "merge"):
        # The pinned cluster and merge parsers accept a JSON label and a missing object prefix.
        text = re.sub(r"^json\r?\n", "", text).strip()
        if re.match(r'^"?[a-zA-Z_]\w*"\s*:', text):
            text = ("{" if text.startswith('"') else '{"') + text
            status = "repaired"
    decoder = json.JSONDecoder(object_pairs_hook=unique_fields, parse_constant=reject_constant)
    try:
        data = decoder.decode(text)
    except json.JSONDecodeError:
        # Permit literal layout characters inside strings and one surplus closing delimiter.
        # raw_decode still requires the entire object, including every string, to be closed.
        if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", text):
            raise ValueError("Unexpected control character")
        loose = json.JSONDecoder(strict=False, object_pairs_hook=unique_fields, parse_constant=reject_constant)
        try:
            data, end = loose.raw_decode(text)
        except json.JSONDecodeError as error:
            # A backslash before an apostrophe is illegal inside a double-quoted JSON string.
            # Edit only the offending escape identified by the decoder, preserving valid backslashes.
            if (stage not in ("proposal", "audit") or error.msg != "Invalid \\escape"
                    or text[error.pos:error.pos + 2] != "\\'"):
                raise
            text = text[:error.pos] + text[error.pos + 1:]
            data, end = loose.raw_decode(text)
        tail = text[end:].strip()
        if tail not in ("", ")", "}", "]"):
            if stage not in ("proposal", "audit") or not tail.startswith("{") or not isinstance(data, dict):
                raise ValueError("Unexpected data after JSON object")
            repeated = decoder.decode(tail)
            # Canonical JSON distinguishes strings, booleans and numbers even when Python equality does not.
            if json.dumps(data, sort_keys=True) != json.dumps(repeated, sort_keys=True):
                raise ValueError("Multiple different JSON objects")
        status = "repaired"
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    fields = {"summary": ("summary",), "merge": ("proposed_content",),
              "proposal": ("theme", "suggested_edit"), "audit": ("reason",)}[stage]
    for field in fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"Missing or empty {field}")
    if stage in ("summary", "proposal"):
        field = "observations" if stage == "summary" else {"positive": "reinforce", "negative": "soften"}[polarity]
        values = data.get(field)
        if not isinstance(values, list) or not all(isinstance(item, str) for item in values):
            raise ValueError(f"Expected {field} to be an array of strings")
    if stage == "audit" and type(data.get("supported")) is not bool:
        raise ValueError("Expected a boolean supported verdict")
    normalized = json.dumps(data, ensure_ascii=False, allow_nan=False)
    normalized.encode("utf-8")  # The worker writes the decoded skill and summaries as UTF-8.
    if re.search(r"</?think>", normalized, re.IGNORECASE):
        raise ValueError("Thinking marker in model-authored JSON fields")
    return normalized, status

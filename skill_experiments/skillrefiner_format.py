"""Decode a completed SkillRefiner summary or merge without rewriting its field values."""
import json
import re


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError("Duplicate JSON key")
        fields[key] = value
    return fields


def reject_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def format_response(stage, final, closed, finish):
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
    if stage == "merge":
        # The pinned merge parser also accepts a bare language label or a missing object prefix.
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
        data, end = loose.raw_decode(text)
        if text[end:].strip() not in ("", ")", "}", "]"):
            raise ValueError("Unexpected data after JSON object")
        status = "repaired"
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    field = {"summary": "summary", "merge": "proposed_content"}[stage]
    if not isinstance(data.get(field), str) or not data[field].strip():
        raise ValueError(f"Missing or empty {field}")
    if stage == "summary":
        observations = data.get("observations")
        if not isinstance(observations, list) or not all(isinstance(item, str) for item in observations):
            raise ValueError("Expected an observations array of strings")
    normalized = json.dumps(data, ensure_ascii=False, allow_nan=False)
    normalized.encode("utf-8")  # The worker writes the decoded skill and summaries as UTF-8.
    if re.search(r"</?think>", normalized, re.IGNORECASE):
        raise ValueError("Thinking marker in model-authored JSON fields")
    return normalized, status

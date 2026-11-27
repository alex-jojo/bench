"""Shared, conservative compatibility for Trace2Skill analysis reports."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import re


POLICY = "shared_analysis_error_grouped_v1"
SUCCESS_POLICY = "shared_success_report_titles_v2"
_GROUP = re.compile(r"^#[ \t]+(Failure Cause Items|Failure Memory Items)[ \t]*\r?$", re.MULTILINE)
_NUMBERED = re.compile(r"^#[ \t]+(Failure Cause Item|Failure Memory Item)[ \t]+\d+[ \t]*\r?$", re.MULTILINE)
_HEADING = re.compile(r"^(#{1,2})[ \t]+(.+?)[ \t]*\r?$", re.MULTILINE)
_FIELDS = ("Title", "Description", "Content")
_FIELD = re.compile(r"^(Title|Description|Content|Relation to Skill|Skill Reflection)(?:[ \t]*:[ \t]*(.*))?$")
_TYPES = {"Failure Cause Items": "failure_cause", "Failure Memory Items": "failure_memory"}
_SINGULAR = {"failure_cause": "Failure Cause Item", "failure_memory": "Failure Memory Item"}


@dataclass
class AnalysisReport:
    items: list[dict]
    audit: dict
    normalized_text: str | None = None


def _body(text):
    """Permit one enclosing Markdown fence; reject nested fences in fallback."""
    value = text.strip()
    match = re.fullmatch(r"```(?:markdown|md)?[ \t]*\r?\n(.*?)\r?\n```", value, re.DOTALL)
    return match[1] if match else value


def parse_error_report(text, upstream_parser):
    """Keep valid upstream items; only recover unambiguous grouped field triples.

    No LLM repair, invented fields, content edits, or partial-record acceptance.
    The caller retains text unchanged and may store normalized_text separately.
    """
    audit = {"policy": POLICY, "source_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}

    def reject(reason):
        return AnalysisReport([], {**audit, "mode": "rejected", "reason": reason, "item_count": 0})

    body = _body(text)
    groups = list(_GROUP.finditer(body))
    original = upstream_parser(text)
    if not groups:
        if not original or any(not all(item.get(k, "").strip() for k in ("title", "description", "content")) for item in original):
            return reject("upstream parser did not return complete numbered items")
        return AnalysisReport(original, {**audit, "mode": "upstream_numbered", "item_count": len(original)})
    if original or _NUMBERED.search(body):
        return reject("mixed numbered items and plural group headings")
    if "```" in body or "~~~" in body:
        return reject("nested code fences make grouped item boundaries ambiguous")
    if body[:groups[0].start()].strip():
        return reject("text before the first group cannot be assigned to an item")

    normalized, expected, spans, seen_groups = [], [], [], set()
    inline_fields = 0
    for index, group in enumerate(groups):
        group_name = group[1]
        if group_name in seen_groups:
            return reject("duplicate plural group heading")
        seen_groups.add(group_name)
        kind = _TYPES[group_name]
        start = group.end()
        end = groups[index + 1].start() if index + 1 < len(groups) else len(body)
        section = body[start:end]
        headings = list(_HEADING.finditer(section))
        if not headings or section[:headings[0].start()].strip():
            return reject("group must start with a complete Title/Description/Content item")
        optional = "Relation to Skill" if kind == "failure_cause" else "Skill Reflection"
        fields = [_FIELD.fullmatch(h[2]) for h in headings]
        item_starts = [i for i, h in enumerate(headings)
                       if h[1] == "##" and fields[i] is not None and fields[i][1] == "Title"]
        if not item_starts or item_starts[0] != 0:
            return reject("group contains fields before its first Title")
        for number, first in enumerate(item_starts, 1):
            following = item_starts[number] if number < len(item_starts) else len(headings)
            selected = headings[first:following]
            selected_fields = fields[first:following]
            names = [field[1] if field else None for field in selected_fields]
            if any(h[1] != "##" for h in selected) or names not in [list(_FIELDS), [*_FIELDS, optional]]:
                return reject("fields are missing, duplicated, out of order, or unrecognized")
            item_end = headings[following].start() if following < len(headings) else len(section)
            values, canonical_fields = {}, []
            for field_index, heading in enumerate(selected):
                value_end = selected[field_index + 1].start() if field_index + 1 < len(selected) else item_end
                field = selected_fields[field_index]
                inline = field[2]
                raw_value = (inline if inline is not None else "") + section[heading.end():value_end]
                value = raw_value.strip()
                if not value:
                    return reject("an item field is empty")
                values[field[1]] = value
                canonical_fields.append(f"## {field[1]}\n" + raw_value)
                inline_fields += int(inline is not None)
            # Normalize heading syntax and field separators, preserving every
            # observed field value. Verify equality again through upstream.
            item_start = selected[0].start()
            fragment = section[item_start:item_end]
            normalized.append(f"# {_SINGULAR[kind]} {number}\n\n" + "\n\n".join(canonical_fields))
            expected.append({"type": kind, "number": number, "title": values["Title"],
                             "description": values["Description"], "content": values["Content"],
                             "relation_to_skill" if kind == "failure_cause" else "skill_reflection": values.get(optional, "")})
            spans.append({"type": kind, "number": number, "start_in_unwrapped_text": start + item_start,
                          "end_in_unwrapped_text": start + item_end,
                          "copied_fragment_sha256": hashlib.sha256(fragment.encode("utf-8")).hexdigest()})
    canonical = "\n".join(normalized)
    parsed = upstream_parser(canonical)
    if not parsed or parsed != expected:
        return reject("normalized parse changed an observed field or lost an item")
    return AnalysisReport(parsed, {**audit, "mode": "grouped_compatible", "item_count": len(parsed),
        "normalized_sha256": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
        "source_spans": spans, "inline_fields_normalized": inline_fields,
        "fields_preserved": True}, canonical)



def _normalize_grouped_success(text):
    """Number a single group of complete inline-title items."""
    body = _body(text).replace("\r\n", "\n")
    parts = re.split(r"^# Success Memory Items[ \t]*$", body, flags=re.MULTILINE)
    if len(parts) != 2 or any(fence in body for fence in ("~~~", "```")):
        return None
    preamble, group = parts
    if preamble.strip():
        if not re.match(r"# Observed (?:Workflow|Transition|Applicability) Evidence[ \t]*\n", preamble.lstrip()):
            return None
        if re.search(r"^#+[ \t]+(?:Success Memory Item|Title|Description|Content)\b", preamble, re.MULTILINE):
            return None

    headings = list(re.finditer(r"^#{1,6}[ \t]+[^\n]+", group, re.MULTILINE))
    if not headings or group[:headings[0].start()].strip() or len(headings) % 3:
        return None
    normalized = []
    for start in range(0, len(headings), 3):
        title, description, content = headings[start:start + 3]
        value = re.fullmatch(r"##[ \t]+Title:[ \t]*(\S.*)", title[0].rstrip())
        if not value or description[0].rstrip() != "## Description" or content[0].rstrip() != "## Content":
            return None
        if group[title.end():description.start()].strip():
            return None
        end = headings[start + 3].start() if start + 3 < len(headings) else len(group)
        number = len(normalized) + 1
        normalized.append(f"# Success Memory Item {number}\n\n## Title\n{value[1]}\n" + group[description.start():end])
    return "".join(normalized)


def _restore_numbered_titles(text, items):
    """Insert only a missing Title heading before an existing standalone bold title."""
    body = _body(text).replace("\r\n", "\n")
    if any(fence in body for fence in ("~~~", "```")):
        return None
    headings = list(re.finditer(r"^# Success Memory Item (\d+)[ \t]*$", body, re.MULTILINE))
    numbers = [int(heading[1]) for heading in headings]
    if numbers != [item["number"] for item in items] or len(set(numbers)) != len(numbers):
        return None
    insertions = []
    expected = []
    for index, (heading, item) in enumerate(zip(headings, items)):
        if not item["description"].strip() or not item["content"].strip():
            return None
        if item["title"].strip():
            expected.append(item)
            continue
        end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        section = body[heading.end():end]
        match = re.match(r"\s*(\*\*[^\s*](?:[^\n*]*[^\s*])?\*\*)[ \t]*\n\s*## Description[ \t]*\n", section)
        if not match or re.findall(r"^#+[ \t]+([^\n]+?)\s*$", section, re.MULTILINE) != ["Description", "Content"]:
            return None
        insertions.append(heading.end() + match.start(1))
        expected.append({**item, "title": match[1]})
    if not insertions:
        return None
    for offset in reversed(insertions):
        body = body[:offset] + "## Title\n" + body[offset:]
    return body, expected


def parse_analysis_report(text, successful, upstream_parser, *, allow_grouped_success=True):
    """Prefer the upstream parse. Normalize only recoverable success heading variants."""
    if successful:
        items = upstream_parser(text)
        audit = {"policy": POLICY, "mode": "upstream_success",
                 "source_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                 "raw_output_unchanged": True, "item_count": len(items)}
        if not allow_grouped_success or (items and all(
                all(item[key].strip() for key in ("title", "description", "content")) for item in items)):
            return AnalysisReport(items, audit)
        audit["success_policy"] = SUCCESS_POLICY
        if items:
            repair = _restore_numbered_titles(text, items)
            if repair:
                normalized, expected = repair
                recovered = upstream_parser(normalized)
                if recovered == expected:
                    audit.update(mode="numbered_success_title_compatible",
                                 normalized_sha256=hashlib.sha256(normalized.encode("utf-8")).hexdigest())
                    return AnalysisReport(recovered, audit, normalized)
        else:
            normalized = _normalize_grouped_success(text)
            if normalized is not None:
                recovered = upstream_parser(normalized)
                if recovered and all(all(item[k].strip() for k in ("title", "description", "content"))
                                     for item in recovered):
                    audit.update(mode="grouped_success_compatible", item_count=len(recovered),
                                 normalized_sha256=hashlib.sha256(normalized.encode("utf-8")).hexdigest())
                    return AnalysisReport(recovered, audit, normalized)
        audit.update(mode="rejected", reason="incomplete or ambiguous success fields",
                     upstream_item_count=len(items), item_count=0)
        return AnalysisReport([], audit)
    result = parse_error_report(text, upstream_parser)
    result.audit["raw_output_unchanged"] = True
    return result


# Preserve the import used by the earlier local Puzzle repair. The implementation
# and the pipeline default are now environment-independent.
parse_puzzle_error_report = parse_error_report

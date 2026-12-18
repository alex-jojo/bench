"""Shared Markdown-link resolution for staged Trace2Skill directories.

Recover explicit local references from the current instance's patches. Leave
unresolved references in the draft for the original validation and verification.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import replace
import posixpath
import re
from urllib.parse import quote, unquote, urlsplit

from markdown_it import MarkdownIt

POLICY = "repair-unambiguous-local-references-v4"
_MARKDOWN = MarkdownIt("commonmark")


class SkillPatchError(ValueError):
    """A patch cannot safely be staged."""


def file_path(value):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value or "\x00" in value:
        raise SkillPatchError(f"Invalid skill file path: {value!r}")
    if value.startswith("/") or ".." in value.split("/"):
        raise SkillPatchError(f"Skill file path escapes directory: {value!r}")
    result = posixpath.normpath(value)
    if result == ".":
        raise SkillPatchError("A skill file path must name a file")
    return result


def local_target(source, href):
    """Resolve a Markdown URI relative to its document, excluding externals."""
    uri = urlsplit(href)
    if uri.scheme or uri.netloc or not uri.path:
        return None
    path = unquote(uri.path)
    if "\\" in path or ":" in path or "\x00" in path or path.startswith("/"):
        raise SkillPatchError(f"Invalid local link path: {href!r}")
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source), path))
    if target in (".", "..") or target.startswith("../"):
        raise SkillPatchError(f"Local link escapes skill directory: {href!r}")
    return target


def links(text):
    # CommonMark handles inline/reference links, titles, escapes and fenced code.
    for token in _MARKDOWN.parse(text):
        for child in token.children or ():
            if child.type in ("link_open", "image"):
                yield child.attrGet("href" if child.type == "link_open" else "src")


def reference_issues(state, required_paired=()):
    state = {file_path(path): content for path, content in state.items()}
    issues, incoming = [], set()
    for source, content in sorted(state.items()):
        if not source.lower().endswith(".md"):
            continue
        for href in links(content):
            try:
                target = local_target(source, href)
            except (ValueError, SkillPatchError) as error:
                issues.append({"source": source, "link": href, "reason": str(error)})
                continue
            if target is None:
                continue
            if target != source:
                incoming.add(target)
            if target not in state:
                candidates = sorted(p for p in state if posixpath.basename(p) == posixpath.basename(target))
                issues.append({"source": source, "link": href, "target": target,
                               "reason": "missing local target", "same_basename_files": candidates})
    for path in sorted(set(required_paired) & state.keys()):
        if path != "SKILL.md" and path.lower().endswith(".md") and path not in incoming:
            issues.append({"source": path, "target": path,
                           "reason": "new Markdown file has no paired incoming link"})
    return issues


def headings(text):
    """Literal ATX headings from the draft, excluding code samples."""
    lines = text.splitlines()
    return [lines[token.map[0]].strip() for token in _MARKDOWN.parse(text)
            if token.type == "heading_open" and lines[token.map[0]].startswith("#")]


def match_heading(text, target):
    """Correct only a heading-level mismatch with one exact title in the draft."""
    if not re.match(r"^#{1,6} ", target):
        return target
    titles = headings(text)
    if target in titles:
        return target
    matches = [h for h in titles if h.lstrip("# ") == target.lstrip("# ")]
    return matches[0] if len(matches) == 1 else target


def verification_edits(state, issues):
    """Suggest literal patch operations against the current draft, in application order."""
    edits = []
    draft = dict(state)
    for issue in issues:
        source = issue["source"]
        if issue["reason"] == "missing local target" and not issue["same_basename_files"]:
            href = issue["link"]
            body = draft[source]
            expected = Counter(links(body))
            expected.subtract([href])
            for match in re.finditer(r"(?<!!)\[([^\[\]\n]+)\]\(" + re.escape(href) + r"\)", body):
                # Upstream replaces only the first literal occurrence. Check the
                # CommonMark result so a code sample cannot consume the edit.
                repaired = body.replace(match[0], match[1], 1)
                if Counter(links(repaired)) == expected:
                    edits.append(dict(file=source, op="replace_in_section", old_text=match[0], content=match[1]))
                    draft[source] = repaired
                    break
        elif issue["reason"] == "new Markdown file has no paired incoming link":
            target = issue["target"]
            # One explicit index entry preserves the generated file, including
            # orphan files never mentioned in the main skill.
            label = re.sub(r"([\\\[\]\x60*_])", r"\\\1", posixpath.splitext(posixpath.basename(target))[0])
            link = f"- [{label}]({quote(target, safe='/')})"
            root = draft["SKILL.md"]
            titles = headings(root)
            if titles:
                heading = next((h for h in titles if h.lstrip("# ").casefold() == "references"), titles[-1])
                edits.append(dict(file="SKILL.md", op="append_to_section", target_section=heading, content=link))
            else:
                edits.append(dict(file="SKILL.md", op="add_section", target_section="## References", content=link))
                draft["SKILL.md"] = root + "\n\n## References\n" + link
    return edits


def _link_mention(text, target, allow_reference_name):
    """Link a literal prose path, or a named entry in the References section."""
    header = re.match(r"\A---[ \t]*\r?\n.*?\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    start = header.end() if header else 0
    lines = text[start:].splitlines(keepends=True)
    section_level = 0
    name = posixpath.basename(target)
    path = re.compile(r"(?<![^\s(])(?:\./)?" + re.escape(target) +
                      r"(?=$|[\s,;:!?)]|\.(?:\s|$))")
    entry = re.compile(r"^" + re.escape(name) + r"(?=\s*(?:$|:))")
    tokens = _MARKDOWN.parse("".join(lines))
    href = quote(target, safe="/")
    expected_links = Counter(links(text))
    expected_links[href] += 1
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            level = int(token.tag[1:])
            if level <= section_level:
                section_level = 0
            if tokens[index + 1].content.strip().casefold() == "references":
                section_level = level
        if token.type != "inline" or not token.map:
            continue
        visible_text = [child.content for child in token.children or () if child.type == "text"]
        for idx in range(*token.map):
            line = lines[idx]
            spans = [match.span() for match in path.finditer(line)]
            if allow_reference_name and section_level:
                # A short name here identifies a file explicitly created under references/.
                visible = re.sub(r"^\s*(?:#{1,6}\s+|[-*+]\s+)?", "", line)
                if entry.match(visible):
                    offset = len(line) - len(visible)
                    spans.append((offset, offset + len(name)))
            for left, right in spans:
                label = line[left:right]
                if not any(label in chunk for chunk in visible_text):
                    continue
                escaped = re.sub(r"([\\\[\]\x60*_])", r"\\\1", label)
                line_with_link = line[:left] + f"[{escaped}]({href})" + line[right:]
                proposal = text[:start] + "".join(lines[:idx] + [line_with_link] + lines[idx + 1:])
                # The occurrence must become a real link without disturbing existing markup.
                if Counter(links(proposal)) == expected_links:
                    return proposal
    return text


def repair_references(draft, initial_files, translated_edits, create_history):
    """Resolve only local reference issues with an unambiguous source in this run."""
    state = dict(draft)
    repairs = []
    bodies = {}
    for source in sorted(create_history):
        for path, body in create_history[source]:
            bodies.setdefault(path, {}).setdefault(body, source)
    created = {edit.file for edit in translated_edits if edit.op == "create"}
    deleted = {edit.file for edit in translated_edits if edit.op == "delete_file"}
    while True:
        issues = reference_issues(state, state.keys() - initial_files)
        changed = False
        for issue in issues:
            target = issue.get("target", "")
            if issue["reason"] != "missing local target" or target in state or target in deleted:
                continue
            sources = bodies.get(target, {})
            if len(sources) != 1 or target in initial_files:
                continue
            if any(p.startswith(target + "/") or target.startswith(p + "/") for p in state):
                continue
            body, origin = next(iter(sources.items()))
            if body.strip():
                state[target] = body
                changed = True
                repairs.append({"action": "restore_create", "target": target, "source": origin})
        if not changed:
            break

    for issue in issues:
        if issue["reason"] != "new Markdown file has no paired incoming link" or "SKILL.md" not in state:
            continue
        target = issue["target"]
        name = posixpath.basename(target)
        listed = (target in created and posixpath.dirname(target) == "references"
                  and sum(posixpath.basename(p) == name for p in state) == 1)
        text = _link_mention(state["SKILL.md"], target, listed)
        if text != state["SKILL.md"]:
            state["SKILL.md"] = text
            repairs.append({"action": "link_mention", "source": "SKILL.md", "target": target})
    return state, repairs


def normalize_edits(edits, supported, aliases):
    result = []
    for edit in edits:
        op = aliases.get(edit.op, edit.op)
        if op not in supported:
            raise SkillPatchError(f"Unsupported patch operation {edit.op!r} in {edit.file!r}")
        result.append(replace(edit, file=file_path(edit.file), op=op))
    return result

"""Shared Markdown-link resolution for staged Trace2Skill directories.

Never infer a target from its basename or discard a model's file body. A draft
may need verification; only a fully validated directory can become a skill.
"""
from __future__ import annotations

from dataclasses import replace
import posixpath
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

POLICY = "preserve-patches-resolve-local-links-v2"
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


def normalize_edits(edits, supported, aliases):
    result = []
    for edit in edits:
        op = aliases.get(edit.op, edit.op)
        if op not in supported:
            raise SkillPatchError(f"Unsupported patch operation {edit.op!r} in {edit.file!r}")
        result.append(replace(edit, file=file_path(edit.file), op=op))
    return result

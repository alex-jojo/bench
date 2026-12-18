"""Recorded adaptation around the pinned upstream evolution scheduler.

Retain complete patches for staged reference validation and verification.
MAP and MERGE use the pinned upstream's message builders.
Generated scripts are never executed and hidden answers are never supplied.
"""
from __future__ import annotations

from collections import Counter
import dataclasses
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

from .skill_references import (POLICY as REFERENCE_POLICY, headings, match_heading, normalize_edits,
                              reference_issues, repair_references, verification_edits, file_path, SkillPatchError)

REVISION = '3d0b52a140f002a512930252b613c49048f7d5ac'


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def serializable(value):
    if dataclasses.is_dataclass(value):
        return serializable(dataclasses.asdict(value))
    if isinstance(value, dict):
        return {k: serializable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(v) for v in value]
    return value


def checked_path(directory, relative):
    if '\\' in relative or PurePosixPath(relative).is_absolute() or ':' in relative:
        raise ValueError('Invalid skill path: ' + relative)
    parts = PurePosixPath(relative).parts
    if not parts or any(p in ('..', '.') for p in parts):
        raise ValueError('Skill path must stay inside its directory')
    result = Path(directory).joinpath(*parts)
    if not result.resolve().is_relative_to(Path(directory).resolve()):
        raise ValueError('Skill path escapes directory')
    return result


def verify_upstream(upstream):
    upstream = Path(upstream).resolve()
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=upstream, text=True).strip()
    dirty = subprocess.check_output(['git', 'status', '--porcelain'], cwd=upstream, text=True)
    if revision != REVISION or dirty.strip():
        raise ValueError('A clean pinned Trace2Skill checkout is required')
    sys.path.insert(0, str(upstream))
    from skill_evolver import parallel_success_evolving_agent as success
    if not Path(success.__file__).resolve().is_relative_to(upstream):
        raise ValueError('Another upstream checkout is already imported')
    return success


def validate_skill(directory, max_lines=500, frontmatter=None, initial_files=None):
    """Check file format and resolvable local references, not classification logic."""
    directory = Path(directory)
    root = directory / 'SKILL.md'
    if not root.is_file() or root.is_symlink():
        return False, 'Missing regular SKILL.md'
    try:
        text = root.read_text(encoding='utf-8')
        parts = text.split('---', 2)
        if len(parts) != 3 or parts[0] or not parts[2].strip():
            return False, 'Missing YAML frontmatter or body'
        if frontmatter is not None and parts[1] != frontmatter:
            return False, 'Initial name and description changed'
        if not all(re.search(r'^' + field + r':\s*\S', parts[1], re.M) for field in ('name', 'description')):
            return False, 'Missing name or description'
        if len(text.splitlines()) > max_lines:
            return False, 'SKILL.md exceeds line budget'
        state = {}
        for p in directory.rglob('*'):
            if p.is_symlink():
                return False, 'Skill symlinks are not supported'
            if p.is_file():
                checked_path(directory, p.relative_to(directory).as_posix())
                state[p.relative_to(directory).as_posix()] = p.read_text(encoding='utf-8')
        new_files = set(state) - set(initial_files) if initial_files is not None else set()
        problems = reference_issues(state, new_files)
        if problems:
            return False, 'Local reference validation failed: ' + json.dumps(problems, ensure_ascii=False)
        return True, 'Directory format checked; semantic correctness not asserted'
    except (ValueError, UnicodeError) as error:
        return False, str(error)


def load_mail_evolver(upstream, record_mode='success'):
    success = verify_upstream(upstream)
    bases = {'success': success.SuccessParallelSkillEvolver,
             'combined': success.CombinedParallelSkillEvolver}
    Base = bases[record_mode]

    class RecordedUpstreamEvolver(Base):
        def __init__(self, **kwargs):
            self.failed_maps, self.failed_merges = [], []
            self.reference_audit = []
            self.patch_audit = []
            self.create_history = {}
            super().__init__(**kwargs)
            frontmatter = (self.skill_dir / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1]
            self.initial_files = set(self.read_skill_state())
            self._evolver.validate_skill = lambda: validate_skill(
                self.skill_dir, self.max_skill_lines, frontmatter, self.initial_files)
            apply = self._evolver.apply_edits

            def checked_apply(edits):
                for edit in edits:
                    checked_path(self.skill_dir, edit.relative_path)
                    if file_path(edit.relative_path).casefold() == 'skill.md':
                        if edit.action != 'modify' or edit.relative_path != 'SKILL.md':
                            raise SkillPatchError('SKILL.md cannot be created, deleted or renamed')
                        parts = edit.content.split('---', 2)
                        if len(parts) != 3 or parts[0] or parts[1] != frontmatter or not parts[2].strip():
                            raise SkillPatchError('A patch would damage the original SKILL.md frontmatter or body')
                apply(edits)
            self._evolver.apply_edits = checked_apply

        def _audit_patch(self, **record):
            self.patch_audit.append(record)
            if self.output_dir:
                write_json(self.output_dir / 'PATCH_GUARD.json', self.patch_audit)

        def _protect_root(self, state, edits):
            """Give the verifier one chance to replace only unsafe file operations."""
            from skill_evolver.parallel_evolving_agent import _SUPPORTED_PATCH_OPS, _PATCH_OP_ALIASES
            edits = normalize_edits(edits, _SUPPORTED_PATCH_OPS, _PATCH_OP_ALIASES)
            blocked = [i for i, e in enumerate(edits)
                       if e.file.casefold() == 'skill.md' and e.op in ('create', 'delete_file')]
            if not blocked:
                return edits
            proposal = [dataclasses.asdict(e) for e in edits]
            self._audit_patch(action='blocked_root_operation', indices=blocked, proposed=proposal)
            message = self._build_verification_user_message(
                state, 'SKILL.md already exists. File-level creation or deletion would destroy the original skill.')
            message += (
                '\n\nThe following proposed edits have NOT been applied. Return one JSON patch containing '
                'only replacements for the blocked edits at zero-based indices ' + json.dumps(blocked) +
                '. All other edits will be retained automatically. Preserve each blocked create body verbatim '
                'in a targeted section edit or a new references/*.md file. Include a Markdown link from '
                'SKILL.md for each new reference unless already present in the proposed edits. '
                'Never create or delete SKILL.md. Preserve its YAML exactly.\n' +
                json.dumps(proposal, ensure_ascii=False))
            with self.client.scope('verification'):
                response = self.client.chat([dict(role='system', content=self._verification_system_prompt),
                                             dict(role='user', content=message)])
            fix = self._coalesce_patches(self._parse_patches(response, tag='patch'))
            if not fix or not fix.edits:
                raise SkillPatchError('No replacement for blocked SKILL.md operations')
            replacements = normalize_edits(fix.edits, _SUPPORTED_PATCH_OPS, _PATCH_OP_ALIASES)
            occupied = set(state) | {e.file for e in edits if e.op == 'create'}
            for e in replacements:
                if e.op == 'delete_file' or (e.op == 'create' and
                        (not e.file.startswith('references/') or e.file in occupied or not e.file.endswith('.md'))):
                    raise SkillPatchError('Unsafe replacement for blocked SKILL.md operations')
                if e.op == 'create':
                    occupied.add(e.file)
            bodies = Counter(edits[i].content for i in blocked if edits[i].op == 'create')
            if bodies - Counter(e.content for e in replacements):
                raise SkillPatchError('Correction did not preserve the blocked creation content')
            corrected = edits[:blocked[0]] + replacements + [
                e for i, e in enumerate(edits) if i > blocked[0] and i not in blocked]
            # The pinned applicator skips missing sections. Check the resulting text as well as the JSON.
            preview, _, _ = super().run_apply_phase_programmatic(
                state, dataclasses.replace(fix, edits=corrected))
            for body, count in bodies.items():
                if not body.strip() or sum(e.content.count(body) for e in preview if e.action != 'delete') < count:
                    raise SkillPatchError('Blocked creation content missing from the corrected draft')
            self._audit_patch(action='corrected_root_operation', replacements=serializable(replacements))
            return corrected

        def run_apply_phase_programmatic(self, skill_state, final_patch):
            # Verification applies its own patches directly, bypassing translation.
            edits = self._protect_root(skill_state, final_patch.edits)
            return super().run_apply_phase_programmatic(skill_state, dataclasses.replace(final_patch, edits=edits))

        def _check_candidate(self, state, edits, phase):
            from skill_evolver.parallel_evolving_agent import (Patch, PatchEdit, _SUPPORTED_PATCH_OPS,
                                                              _PATCH_OP_ALIASES)
            edits = normalize_edits(edits, _SUPPORTED_PATCH_OPS, _PATCH_OP_ALIASES)
            # This applies only in memory. Keep mismatched create/link operations
            # together in the private working draft so verification sees the body.
            # MAP patches are proposals. MERGE can correct them before any file is written.
            candidate, _, _ = super().run_apply_phase_programmatic(
                state, Patch(reasoning='reference preflight', edits=edits, changelog_entries=[]))
            final_state = {e.relative_path: e.content for e in candidate if e.action != 'delete'}
            retained = len(edits)
            repairs = []
            if phase == 'translation':
                repaired, repairs = repair_references(final_state, self.initial_files, edits, self.create_history)
                for path, body in repaired.items():
                    if path not in final_state:
                        edits.append(PatchEdit(file=path, op='create', content=body))
                    elif body != final_state[path]:
                        edits.append(PatchEdit(file=path, op='replace_in_section',
                                               old_text=final_state[path], content=body))
                final_state = repaired
            problems = reference_issues(final_state, set(final_state) - self.initial_files)
            self.reference_audit.append({'phase': phase, 'policy': REFERENCE_POLICY,
                'retained_operations': retained, 'local_repairs': repairs, 'issues_for_verification': problems,
                'silently_dropped_operations': 0})
            if self.output_dir:
                write_json(self.output_dir / 'REFERENCE_AUDIT.json', self.reference_audit)
            return edits

        def _enforce_create_pairing(self, patches, skill_state):
            from dataclasses import replace
            patches = [replace(p, edits=self._check_candidate(skill_state, p.edits, 'map'))
                       for p in patches]
            self.create_history = {}
            for index, patch in enumerate(patches, 1):
                self._record_creates(f'map_patches/patch_{index:04d}.json', [patch])
            return patches

        def _record_creates(self, source, patches):
            creates = []
            for patch in patches:
                for edit in patch.edits:
                    if edit.op == 'create':
                        try:
                            path = file_path(edit.file)
                        except SkillPatchError:
                            continue
                        creates.append((path, edit.content))
            # Each merge worker publishes its own batch before translation begins.
            self.create_history[source] = creates

        def _sanitize_translated_edits(self, skill_state, edits):
            return self._check_candidate(skill_state, self._protect_root(skill_state, edits), 'translation')

        def _parse_patches(self, *args, **kwargs):
            patches = super()._parse_patches(*args, **kwargs)
            if kwargs.get('phase') == 'verification':
                state = self.read_skill_state()
                for patch in patches:
                    for e in patch.edits:
                        if e.op == 'append_to_section' and e.file in state and e.target_section:
                            heading = match_heading(state[e.file], e.target_section)
                            if heading != e.target_section:
                                self._audit_patch(action='match_heading', file=e.file,
                                                  proposed=e.target_section, actual=heading)
                                e.target_section = heading
            return patches

        def _build_verification_user_message(self, skill_state, validation_error):
            message = super()._build_verification_user_message(skill_state, validation_error)
            prefix = "Local reference validation failed: "
            issues = []
            if validation_error.startswith(prefix):
                issues = json.loads(validation_error[len(prefix):])
                if not issues:
                    return message
            message += ("\n\nCopy target_section exactly from the current Markdown headings, "
                        "including the # characters.\n" +
                        json.dumps({p: headings(t) for p, t in skill_state.items() if p.endswith('.md')}))
            examples = verification_edits(skill_state, issues)
            if examples:
                message += ("\n\nPreserve existing reference files. If a step depends on a missing file, "
                            "revise it using evidence in this draft or remove the unsupported direction. "
                            "Do not invent the missing file's contents."
                            "\n\nExample edits from this draft. Check all reported occurrences:\n") + json.dumps(
                    examples, ensure_ascii=False, indent=2)
            return message

        def _call_llm(self, system_prompt, user_message, *args, **kwargs):
            phase = next((name for name, attr in [('map', '_map_system_prompt'),
                ('merge', '_merge_system_prompt'), ('translation', '_translation_system_prompt'),
                ('verification', '_verification_system_prompt')]
                if system_prompt == getattr(self, attr, None)), 'evolution_other')
            with self.client.scope(phase):
                return super()._call_llm(system_prompt, user_message, *args, **kwargs)

        def _run_single_map(self, *args, **kwargs):
            try:
                result = super()._run_single_map(*args, **kwargs)
                if not result:
                    self.failed_maps.append('No parsed MAP result')
                return result
            except Exception as error:
                self.failed_maps.append(str(error))
                raise

        def _run_single_merge(self, skill_state, patches, level, merge_idx):
            try:
                result = super()._run_single_merge(skill_state, patches, level, merge_idx)
                if result:
                    self._record_creates(f'prompt_samples/merge_level_{level}/batch_{merge_idx:04d}.md', result)
                else:
                    self.failed_merges.append('No parsed MERGE result')
                return result
            except Exception as error:
                self.failed_merges.append(str(error))
                raise

    return RecordedUpstreamEvolver


def directory_context(directory):
    directory = Path(directory)
    paths = sorted(p for p in directory.rglob('*') if p.is_file())
    paths.sort(key=lambda p: (p.relative_to(directory).as_posix() != 'SKILL.md', p.as_posix()))
    if len(paths) == 1:
        return paths[0].read_bytes()
    result = bytearray(b'# Complete skill directory\n\n')
    for p in paths:
        p.read_text(encoding='utf-8')
        result.extend(('## File ' + p.relative_to(directory).as_posix() + '\n\n').encode())
        result.extend(p.read_bytes())
        result.extend(b'\n\n')
    return bytes(result)

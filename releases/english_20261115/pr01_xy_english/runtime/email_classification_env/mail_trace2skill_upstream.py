"""Minimal mail analysis adaptation followed by the pinned upstream evolver.

The default MAP, MERGE, TRANSLATION and VERIFICATION prompts are inherited.
An explicit prompt_directory selects a frozen, named experimental prompt profile.
This module adds recording, format/path checks and full-directory prompt loading.
It does not execute generated scripts or supply policies or test answers.
"""
from __future__ import annotations

import contextlib
import contextvars
import dataclasses
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import urllib.request
from pathlib import Path, PurePosixPath

REVISION = '3d0b52a140f002a512930252b613c49048f7d5ac'
METHOD = 'Trace2Skill_upstream_prompts_mail_minimal_v1'
PACKAGE = Path(__file__).resolve().parent / 'mail_trace2skill'
PHASE = contextvars.ContextVar('mail_upstream_phase', default='unspecified')
DEFAULT_GENERATION = {'temperature': .6, 'top_p': .95, 'max_tokens': 8192,
    'extra_body': {'chat_template_kwargs': {'enable_thinking': True}, 'top_k': 20}}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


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


def validate_skill(directory, max_lines=500, frontmatter=None):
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
        for p in directory.rglob('*'):
            if p.is_symlink():
                return False, 'Skill symlinks are not supported'
            if p.is_file():
                checked_path(directory, p.relative_to(directory).as_posix())
                content = p.read_text(encoding='utf-8')
                for link in re.findall(r'\]\(([^)]+)\)', content):
                    if '://' in link or link.startswith('#'):
                        continue
                    target = link.split('#', 1)[0]
                    if not target:
                        continue
                    dest = (p.parent / target).resolve()
                    if not dest.is_relative_to(directory.resolve()) or not dest.is_file():
                        return False, 'Missing or escaping local reference: ' + link
        return True, 'Directory format checked; semantic correctness not asserted'
    except (ValueError, UnicodeError) as error:
        return False, str(error)


def render_log(row):
    """Present the original public one-step trajectory without author annotations."""
    initial = row['initial_observation']
    step, = row['steps']
    if initial.get('email_count') != 1 or step.get('step') != 1:
        raise ValueError('Expected one complete one-email trajectory')
    if step['action']['name'] != 'submit_priority':
        raise ValueError('Expected submit_priority')
    if step['action']['arguments']['email_id'] != row['id']:
        raise ValueError('Trace/action ID mismatch')
    email = initial['email']
    if set(email) - {'id', 'thread_id', 'received_at', 'from', 'to', 'subject', 'body'}:
        raise ValueError('Unexpected private fields in email input')
    lines = ['# User', initial['task'], '', '## Trajectory provenance',
             'source: ' + row['source'], 'synthetic: ' + str(row['synthetic']).lower(),
             'is_real_model_rollout: ' + str(row['is_real_model_rollout']).lower(), '',
             '## Initial Observation', json.dumps(initial, ensure_ascii=False, indent=2), '',
             '# Assistant', '## Thought', step.get('thought', '')]
    if step.get('native_thinking'):
        lines += ['', '## Original native thinking', step['native_thinking']]
    lines += ['', '## Action', json.dumps(step['action'], ensure_ascii=False, indent=2), '',
              '# Tool Observation', json.dumps(step['observation'], ensure_ascii=False, indent=2), '']
    return '\n'.join(lines)


def analysis_messages(row, prepared):
    prepared = Path(prepared)
    system = (prepared / 'provenance/analysis_system.txt').read_bytes().decode('utf-8')
    user = (prepared / 'provenance/analysis_user.txt').read_bytes().decode('utf-8')
    return [{'role': 'system', 'content': system},
            {'role': 'user', 'content': user.replace('{agent_log}', render_log(row))}]


def prepare(actors_path, labels, out, expected_count=20, *, prompt_directory=None):
    out = Path(out)
    actors_path = Path(actors_path)
    if not isinstance(labels, dict):
        labels = read_json(labels)
        labels = labels.get('expected_priorities', labels)
    rows = [json.loads(l) for l in actors_path.read_text(encoding='utf-8').splitlines() if l.strip()]
    if len(rows) != expected_count or len({r['id'] for r in rows}) != expected_count:
        raise ValueError('Training count/IDs mismatch')
    if set(labels) != {r['id'] for r in rows}:
        raise ValueError('Training labels and trace IDs must match')
    for row in rows:
        render_log(row)
        if row['steps'][0]['action']['arguments']['priority'] != labels[row['id']]:
            raise ValueError('Training action label not author-verified')
    out.mkdir(parents=True, exist_ok=False)
    (out / 'provenance').mkdir()
    (out / 'provenance/source_traces.jsonl').write_bytes(actors_path.read_bytes())
    write_json(out / 'training_traces.json', rows)
    write_json(out / 'provenance/verified_training_labels.json', labels)
    if prompt_directory is None:
        for source, dest in [('prompts/analysis_system.txt', 'provenance/analysis_system.txt'),
                             ('prompts/analysis_user.txt', 'provenance/analysis_user.txt'),
                             ('templates/initial_SKILL.md', 'initial_SKILL.md')]:
            (out / dest).write_bytes((PACKAGE / source).read_bytes())
    else:
        prompt_directory = Path(prompt_directory)
        for source, dest in [('success_analysis_system.txt', 'provenance/analysis_system.txt'),
                             ('success_analysis_user.txt', 'provenance/analysis_user.txt'),
                             ('initial_SKILL.md', 'initial_SKILL.md')]:
            (out / dest).write_bytes((prompt_directory / source).read_bytes())
        shutil.copytree(prompt_directory, out / 'provenance/prompt_profile')
    files = {p.relative_to(out).as_posix(): sha(p) for p in out.rglob('*') if p.is_file()}
    manifest = {'kind': METHOD, 'training_ids': [r['id'] for r in rows], 'sha256': files,
                'upstream_revision': REVISION, 'model_calls': 0}
    if prompt_directory is not None:
        profile_manifest = Path(prompt_directory) / 'profile_manifest.json'
        manifest['prompt_profile'] = (read_json(profile_manifest)['profile'] if profile_manifest.exists()
                                      else 'mail_priority_english_v2')
    write_json(out / 'manifest.json', manifest)
    return manifest


def load_prepared(prepared):
    prepared = Path(prepared)
    manifest = read_json(prepared / 'manifest.json')
    if manifest['kind'] != METHOD:
        raise ValueError('Legacy prepared inputs need their archived runner')
    for name, digest in manifest['sha256'].items():
        if sha(prepared / name) != digest:
            raise ValueError('Frozen prepared input changed: ' + name)
    return manifest, read_json(prepared / 'training_traces.json')


class RecordingClient:
    def __init__(self, output, model, base_url, generation, *, transport=None,
                 before_request=None, on_response=None, max_calls=200, timeout=600):
        self.output, self.model = Path(output), model
        self.base_url, self.generation = base_url.rstrip('/'), dict(generation)
        self.transport, self.before_request, self.on_response = transport, before_request, on_response
        self.max_calls, self.timeout, self.count = max_calls, timeout, 0
        self.source = 'mock_transport_offline' if transport else 'actual_model_api'
        self.lock = threading.Lock()

    @contextlib.contextmanager
    def scope(self, phase):
        token = PHASE.set(phase)
        try:
            yield
        finally:
            PHASE.reset(token)

    def chat(self, messages, settings=None):
        messages = [dict(m) if isinstance(m, dict) else {'role': m.role, 'content': m.content} for m in messages]
        if self.before_request:
            self.before_request(messages, self.generation['max_tokens'])
        with self.lock:
            if self.count >= self.max_calls:
                raise RuntimeError('Extraction call budget exhausted')
            self.count += 1
            number = self.count
        folder = self.output / f'{number:05d}'
        if folder.exists():
            raise RuntimeError('Refusing to replay or overwrite a recorded call')
        payload = {'model': self.model, 'messages': messages, **self.generation}
        if settings is not None:
            payload.update(settings.to_dict())
        payload.update(payload.pop('extra_body', {}))
        write_json(folder / 'request.json', payload)
        state = {'number': number, 'phase': PHASE.get(), 'source': self.source,
                 'status': 'started', 'attempt': 1}
        write_json(folder / 'status.json', state)
        try:
            if self.transport:
                raw = self.transport(payload, PHASE.get())
            else:
                headers = {'Content-Type': 'application/json'}
                key = os.environ.get('MAILBENCH_API_KEY')
                if key:
                    headers['Authorization'] = 'Bearer ' + key
                request = urllib.request.Request(self.base_url + '/chat/completions',
                    data=json.dumps(payload, ensure_ascii=False).encode('utf-8'), headers=headers)
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    raw = json.load(response)
            write_json(folder / 'raw_response.json', raw)
            if self.on_response:
                self.on_response(folder, raw)
            choice = raw['choices'][0]
            content = choice['message'].get('content') or ''
            final, thinking = content, choice['message'].get('reasoning_content') or ''
            closed = not ('<think>' in content and '</think>' not in content)
            if '</think>' in content:
                thinking, final = content.rsplit('</think>', 1)
                thinking = thinking.removeprefix('<think>').strip()
            elif not closed:
                thinking, final = content, ''
            (folder / 'model_output.txt').write_text(content, encoding='utf-8')
            (folder / 'native_thinking.txt').write_text(thinking, encoding='utf-8')
            (folder / 'final.txt').write_text(final, encoding='utf-8')
            state.update(finish_reason=choice['finish_reason'], thinking_closed=closed, usage=raw.get('usage'))
            if not closed or choice['finish_reason'] != 'stop' or not final.strip():
                raise ValueError('Incomplete generation preserved; no extraction retry')
            state['status'] = 'complete'
            return final
        except Exception as error:
            state.update(status='failed', error=f'{type(error).__name__}: {error}')
            raise
        finally:
            write_json(folder / 'status.json', state)


def load_mail_evolver(upstream, record_mode='success'):
    success = verify_upstream(upstream)
    bases = {'success': success.SuccessParallelSkillEvolver,
             'combined': success.CombinedParallelSkillEvolver}
    Base = bases[record_mode]

    class RecordedUpstreamEvolver(Base):
        # No system/user prompt builder is overridden by this class.
        def __init__(self, **kwargs):
            self.failed_maps, self.failed_merges = [], []
            super().__init__(**kwargs)
            frontmatter = (self.skill_dir / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1]
            self._evolver.validate_skill = lambda: validate_skill(self.skill_dir, self.max_skill_lines, frontmatter)
            apply = self._evolver.apply_edits

            def checked_apply(edits):
                for edit in edits:
                    checked_path(self.skill_dir, edit.relative_path)
                apply(edits)
            self._evolver.apply_edits = checked_apply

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

        def _run_single_merge(self, *args, **kwargs):
            try:
                result = super()._run_single_merge(*args, **kwargs)
                if not result:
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


def audit_instance(folder, actors_path=None):
    folder = Path(folder)
    manifest, rows = load_prepared(folder / 'prepared')
    if actors_path and sha(actors_path) != sha(folder / 'prepared/provenance/source_traces.jsonl'):
        raise ValueError('Archived training source changed')
    bundle = read_json(folder / 'SKILL_BUNDLE.json')
    for name, digest in bundle['files_sha256'].items():
        if sha(checked_path(folder / 'skill', name)) != digest:
            raise ValueError('Frozen skill file changed: ' + name)
    if directory_context(folder / 'skill') != (folder / 'SKILL.md').read_bytes():
        raise ValueError('Full skill context differs from frozen directory')
    return {'passed': True, 'training_count': len(rows), 'skill_files': len(bundle['files_sha256']),
            'context_sha256': sha(folder / 'SKILL.md')}


def extract_instance(folder, actors_path, labels, upstream, *, model='Qwen3-4B',
                     base_url='http://127.0.0.1:18002/v1', generation=None,
                     transport=None, before_request=None, on_response=None,
                     prompt_directory=None):
    folder, actors_path = Path(folder), Path(actors_path)
    prepared, extraction = folder / 'prepared', folder / 'extraction'
    if extraction.exists() or prepared.exists():
        raise RuntimeError('Use a fresh extraction directory; no case replay')
    prepare(actors_path, labels, prepared, 20, prompt_directory=prompt_directory)
    inputs, rows = load_prepared(prepared)
    Evolver = load_mail_evolver(upstream)
    from analysis.report_parsing import parse_success_items
    extraction.mkdir()
    shutil.copytree(prepared, extraction / 'inputs')
    work = extraction / 'working_skill'
    work.mkdir()
    (work / 'SKILL.md').write_bytes((prepared / 'initial_SKILL.md').read_bytes())
    config = dict(generation or DEFAULT_GENERATION)
    client = RecordingClient(extraction / 'calls', model, base_url, config, transport=transport,
                             before_request=before_request, on_response=on_response)
    run = {'method': METHOD, 'status': 'running', 'upstream_revision': REVISION,
        'generation_config': config, 'training_ids': inputs['training_ids'],
        'batch_size': 1, 'merge_batch_size': 5, 'max_workers': 1, 'max_references': 5,
        'actual_model_calls': 0, 'mock_transport_calls': 0, 'source': client.source,
        'map_merge_translation_verification_prompts': 'unmodified_upstream',
        'analysis_prompt': 'minimal_mail_adaptation', 'policy_provided': False,
        'test_data_provided': False,
        'execution_loading': 'all_generated_text_files_verbatim_in_one_step_prompt',
        'failure_policy': 'retain raw calls; reject incomplete MAP/MERGE; no partial skill testing',
        'validation_scope': 'format, paths and references; not classification semantics'}
    if prompt_directory is not None:
        profile = inputs['prompt_profile']
        run.update(method='Trace2Skill_' + profile,
                   prompt_profile=profile,
                   map_merge_translation_verification_prompts='reviewed_english_mail_v2',
                   analysis_prompt='classification_evidence_with_upstream_memory_schema')
    write_json(extraction / 'run_manifest.json', run)
    shutil.copy2(__file__, extraction / 'runner_source.py')
    try:
        records = []
        for row in rows:
            with client.scope('analysis_' + row['id']):
                final = client.chat(analysis_messages(row, prepared))
            report = extraction / 'analysis' / row['id'] / 'success_analysis.md'
            report.parent.mkdir(parents=True)
            report.write_text(final, encoding='utf-8')
            items = parse_success_items(final)
            if any(not all(item.get(k, '').strip() for k in ('title', 'description', 'content')) for item in items):
                raise ValueError('Malformed upstream analysis memory fields')
            record = {'instance_id': row['id'], 'source_file': 'success_analysis.md', 'items': items}
            write_json(report.with_name('analysis.json'), record)
            records.append(record)
        if not any(r['items'] for r in records):
            raise ValueError('No success memories produced')
        write_json(extraction / 'parsed_success_records.json', records)
        evolver = Evolver(client=client, skill_dir=work, batch_size=1, merge_batch_size=5,
            max_workers=1, temperature=.6, max_tokens=config['max_tokens'],
            output_dir=extraction / 'evolution', parse_failure_dir=extraction / 'parse_failures',
            verbose=False, dry_run=False, max_skill_lines=500, max_references=5, patch_pipeline='json')
        if prompt_directory is not None:
            for name in ('map', 'merge', 'translation', 'verification'):
                text = (prepared / 'provenance/prompt_profile' / (name + '_system.txt')).read_bytes().decode('utf-8')
                setattr(evolver, '_' + name + '_system_prompt', text)
        prompts = {'map': evolver._map_system_prompt, 'merge': evolver._merge_system_prompt,
                  'translation': evolver._translation_system_prompt, 'verification': evolver._verification_system_prompt}
        for name, text in prompts.items():
            path = extraction / 'prompts' / (name + '_system.txt')
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode('utf-8'))
        run['effective_prompt_sha256'] = {name: hashlib.sha256(text.encode()).hexdigest() for name, text in prompts.items()}
        result = evolver.run(records, input_mode='records')
        write_json(extraction / 'evolution/result.json', serializable(result))
        if evolver.failed_maps or evolver.failed_merges:
            raise ValueError('A MAP/MERGE failed; upstream partial fallback is not evaluated')
        valid, reason = validate_skill(work)
        if not valid:
            raise ValueError(reason)
        if directory_context(work) == (prepared / 'initial_SKILL.md').read_bytes():
            raise ValueError('No changed skill produced')
        frozen = folder / 'skill'
        shutil.copytree(work, frozen)
        context = directory_context(frozen)
        (folder / 'SKILL.md').write_bytes(context)
        write_json(folder / 'SKILL_BUNDLE.json', {'method': METHOD,
            'files_sha256': {p.relative_to(frozen).as_posix(): sha(p) for p in frozen.rglob('*') if p.is_file()},
            'context_sha256': sha(folder / 'SKILL.md'),
            'root_skill_sha256': sha(frozen / 'SKILL.md'), 'summarized': False})
        audit_instance(folder, actors_path)
        run.update(status='complete', skill_sha256=sha(folder / 'SKILL.md'),
                   frozen_root_skill_sha256=sha(frozen / 'SKILL.md'))
        return folder / 'SKILL.md'
    except Exception as error:
        run.update(status='failed', error=f'{type(error).__name__}: {error}')
        raise
    finally:
        run['actual_model_calls'] = client.count if client.source == 'actual_model_api' else 0
        run['mock_transport_calls'] = client.count if client.source == 'mock_transport_offline' else 0
        write_json(extraction / 'run_manifest.json', run)

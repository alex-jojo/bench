"""Native SkillPyramid APIs on synthetic mail traces; frozen-pyramid test protocol."""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import logging
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import traceback
from unittest.mock import patch

UPSTREAM_COMMIT = 'a0284bda729284c843f0caaba412bfca2d445947'
TRAIN_SHA = '86c5d34bef8bb380306696e4b78d27cf379d20de2c1168343afc409e7a3bcaf1'
TEST_SHA = 'e7674742f748f1f42cd2f412ab0608472ecab64951dfdf3a5d1e25fb7eada2d4'
GENERATION = {'temperature': 0.6, 'top_p': 0.95, 'max_tokens': 4096,
              'chat_template_kwargs': {'enable_thinking': True}}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def tree_hashes(root):
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(Path(root).rglob('*')) if p.is_file()}


@contextlib.contextmanager
def native_optimizer_format_guard():
    """Keep native plain-text parsing when CONTENT embeds an action JSON example.

    Upstream tries arbitrary embedded JSON first, even inside a valid NAME /
    DESCRIPTION / CONTENT block. Reject that JSON candidate so its existing
    plain-text parser can read the unchanged first model output.
    """
    import flow.agents.optimizer as optimizer
    original = optimizer._extract_json_block

    def extract(text):
        lines = optimizer._strip_fences(text).splitlines()
        headers = [optimizer.HEADER_RE.match(line) for line in lines]
        keys = {m.group('key').upper() for m in headers if m}
        if {'NAME', 'CONTENT'} <= keys and not text.lstrip().startswith('{'):
            raise ValueError('Use native plain-text parsing for a labelled skill block')
        return original(text)
    with patch.object(optimizer, '_extract_json_block', side_effect=extract):
        yield


def training_history(row):
    """Expose only actor fields, never author feature/certificate files."""
    if row.get('synthetic') is not True or row.get('is_real_model_rollout') is not False:
        raise ValueError('Expected explicitly synthetic, non-model-rollout demonstrations')
    steps = row['steps']
    if len(steps) != 1 or steps[0]['action']['name'] != 'submit_priority':
        raise ValueError('Expected one submit_priority per demonstration')
    step = steps[0]
    if step['observation'].get('terminal') is not True:
        raise ValueError('Demonstration must terminate on submission')
    return [
        {'role': 'user', 'content': 'Initial Observation:\n' + json.dumps(row['initial_observation'], ensure_ascii=False)},
        {'role': 'assistant', 'content': json.dumps({'thought': step['thought'], 'action': step['action']}, ensure_ascii=False)},
        {'role': 'user', 'content': 'Observation:\n' + json.dumps(step['observation'], ensure_ascii=False)},
    ]


class NativeModel:
    """Transport/config adapter only; upstream algorithms and prompts are unchanged."""
    def __init__(self, root, tokenizer, max_model_len, max_calls=500, transport=None):
        from mail_trace2skill.client import RecordingClient
        self.recorder = RecordingClient(root, 'Qwen3-4B', 'http://127.0.0.1:18008/v1',
                                        GENERATION, timeout=600, max_calls=max_calls, transport=transport)
        self.tokenizer, self.max_model_len = tokenizer, max_model_len
        self.last_error = None
        self.model_name = 'Qwen3-4B'

    @property
    def count(self):
        return self.recorder.count

    def scope(self, name):
        return self.recorder.scope(name)

    def generate(self, prompt, system_prompt=None):
        messages = ([{'role': 'system', 'content': system_prompt}] if system_prompt else [])
        return self.generate_messages(messages + [{'role': 'user', 'content': prompt}])

    def generate_messages(self, messages):
        tokens = len(self.tokenizer.apply_chat_template(messages, tokenize=True,
                     add_generation_prompt=True, enable_thinking=True))
        if tokens + GENERATION['max_tokens'] > self.max_model_len:
            raise ValueError(f'Full input would exceed context: {tokens}+4096>{self.max_model_len}; no truncation')
        try:
            self.last_error = None
            return self.recorder.chat(messages)
        except Exception as error:
            self.last_error = str(error)
            raise


@contextlib.contextmanager
def native_api_model(model):
    import skill_pyramid.api as api
    # Public API creates a TargetModelAdapter internally. Replace only that
    # factory to use our local thinking endpoint and record exact HTTP traffic.
    with patch.object(api, '_build_prompt_model', return_value=model):
        yield api


def make_config(upstream, out):
    import yaml
    from skill_pyramid.config import load_project_config
    payload = yaml.safe_load((upstream / 'config.example.yaml').read_text())
    payload['model'] = {'vendor': 'openai-compatible', 'name': 'Qwen3-4B',
                        'base_url': 'http://127.0.0.1:18008/v1', 'api_key': ''}
    payload['embedding'] = {'name': '', 'base_url': '', 'api_key': ''}
    payload['consolidation']['similarity_backend'] = 'bm25'
    payload['consolidation']['parallel_workers'] = 1
    payload['consolidation']['pair_parallel_workers'] = 1
    payload['consolidation']['embedding_cache_path'] = str(out / 'cache/embedding.db')
    payload['paths']['skill_collection_root'] = str(out / 'seed_skills')
    payload['paths']['generated_collection_root'] = str(out / 'pyramid')
    config_path = out / 'config.yaml'
    config_path.write_text(yaml.safe_dump(payload, allow_unicode=True, sort_keys=False), encoding='utf-8')
    return load_project_config(config_path)


def build_training(args, model, config, progress):
    from flow.agents.optimizer import SkillOptimizer
    from flow.agents.skillpyramid import _empty_task_draft
    from flow.protocol import EvalTask
    from skill_pyramid.module.repository import SkillCollectionRepository
    assert sha(args.training) == TRAIN_SHA
    rows = [json.loads(line) for line in args.training.read_text(encoding='utf-8').splitlines() if line.strip()]
    assert [row['id'] for row in rows] == [f'H{i:02d}' for i in range(1, 21)]
    repo = SkillCollectionRepository(args.out / 'seed_skills')
    optimizer = SkillOptimizer(model=model)  # Original default: up to two attempts.
    instruction = ('Classify one complete business email as P0/P1/P2/P3 using historical examples; '
                   'the only environment action is submit_priority, which ends the episode. '
                   'The supplied demonstration is a manually authored SYNTHETIC successful reference, '
                   'not an actual model rollout. Its action priority is the verified demonstration label. '
                   'No organizational policy is supplied.\n' + args.instruction.read_text(encoding='utf-8'))
    for row in rows:
        progress('seed_skill', current=row['id'])
        task = EvalTask(task_id=row['id'], instruction=instruction)
        draft = _empty_task_draft(task)
        draft.skill_id = 'mail-' + row['id'].lower()
        history = training_history(row)
        write_json(args.out / 'training_inputs' / (row['id'] + '.json'),
                   {'task': {'task_id': task.task_id, 'instruction': task.instruction}, 'history': history})
        reuse = getattr(args, 'reuse_first_seed', None) if row['id'] == 'H01' else None
        with native_optimizer_format_guard():
            if reuse:
                from mail_trace2skill.client import split_response
                raw = read_json(reuse / 'model_calls/00001/raw_response.json')
                status = read_json(reuse / 'model_calls/00001/status.json')
                assert status['phase'] == 'seed/H01' and status['status'] == 'complete'
                _, final, closed, finish = split_response(raw)
                assert closed and finish == 'stop'
                assert read_json(reuse / 'training_inputs/H01.json') == read_json(args.out / 'training_inputs/H01.json')
                from types import SimpleNamespace
                replay_optimizer = SkillOptimizer(model=SimpleNamespace(generate=lambda *a, **k: final))
                skill = replay_optimizer.optimize(task=task, draft=draft, history=history, success=True, steps=1)
                shutil.copytree(reuse / 'model_calls/00001', args.out / 'reused_calls/H01')
                write_json(args.out / 'REUSED_CALLS.json', {'actual_prior_calls': 1,
                           'source': str(reuse), 'response_sha256': sha(reuse / 'model_calls/00001/raw_response.json'),
                           'reason': 'Native labelled-block parser guard; unchanged first raw output'})
            else:
                with model.scope('seed/' + row['id']):
                    skill = optimizer.optimize(task=task, draft=draft, history=history, success=True, steps=1)
        write_json(args.out / 'seed_outputs' / (row['id'] + '.json'), skill.to_dict())
        if not skill.content.strip() or skill.metadata.get('optimized_from_draft') is not True:
            raise RuntimeError(f'{row["id"]}: native optimizer returned empty/fallback skill; preserve and stop')
        skill.metadata.update(synthetic_source=True, is_real_model_rollout=False,
                              demonstration_id=row['id'], actor_source_sha256=TRAIN_SHA)
        repo.save_skill(skill, collection_name='successful-mail-demonstrations', overwrite=False)
    assert len(repo.load_skills()) == 20
    progress('build_pyramid')
    with model.scope('build_pyramid'), native_api_model(model) as api:
        report = api.build_pyramid(args.out / 'seed_skills', args.out / 'pyramid', config=config,
                                   similarity_backend='bm25', cluster_backend='bm25', overwrite=False)
    write_json(args.out / 'BUILD_REPORT.json', report)
    skills = SkillCollectionRepository(args.out / 'pyramid').load_skills()
    if not skills or any(not s.content.strip() for s in skills):
        raise RuntimeError('Native build contains empty skills; preserve and stop')
    frozen = tree_hashes(args.out / 'pyramid')
    write_json(args.out / 'FROZEN_PYRAMID.json', {'files': frozen, 'model_calls_after_build': model.count,
               'skill_count': len(skills), 'test_feedback_updates': False})
    return frozen


def evaluate(args, model, config, frozen, health, tokenizer, progress):
    from one_step_mail import ONE_STEP_TOOLS, OneStepEmailEnvironment, build_prompt, run
    from react_qwen import completion_payload, split_native_thinking
    qpath = args.data / 'test30/public/questions.jsonl'
    apath = args.data / 'test30/author/answer_key.json'
    assert sha(qpath) == TEST_SHA
    questions = [json.loads(line) for line in qpath.read_text(encoding='utf-8').splitlines()]
    assert len(questions) == 30
    # Test material is loaded only AFTER the training pyramid has been frozen.
    answers = {x['id']: x['correct_label'] for x in read_json(apath)['answers']}
    shutil.copyfile(qpath, args.out / 'provenance/questions.jsonl')
    shutil.copyfile(apath, args.out / 'provenance/answer_key.json')
    instruction = args.instruction.read_text(encoding='utf-8')
    action_space = json.dumps(ONE_STEP_TOOLS, ensure_ascii=False)
    context = ('# Single-email priority classification\nEach episode provides one complete business email. '
               'Submit exactly one P0/P1/P2/P3 label using submit_priority; submission ends the episode. '
               'The classification policy is hidden. Historical skills derive from synthetic successful demonstrations.\n'
               + instruction)
    # The public task instruction is the same for every case; the full email
    # is supplied via the native initial_observation parameter, as in upstream flow.
    query = 'Classify this business email as P0/P1/P2/P3 and submit_priority once.\n' + instruction
    rows = []
    for question in questions:
        qid = question['id']
        progress('test_skill_create', current=qid, completed=len(rows))
        assert tree_hashes(args.out / 'pyramid') == frozen
        start_calls = model.count
        case = args.out / 'tests' / qid
        case.mkdir(parents=True)
        try:
            with model.scope('test/' + qid + '/skill_create'), native_api_model(model) as api:
                creation = api.skill_create(query, case / 'creation', pyramid_root=args.out / 'pyramid',
                     retrieval_backend='bm25', config=config, top_k=5, save=True, overwrite=False,
                     initial_observation=json.dumps(question['initial_observation'], ensure_ascii=False),
                     action_space=action_space, context=context)
            write_json(case / 'creation_result.json', creation.to_dict())
            if model.count - start_calls != 2 or not creation.skill.content.strip():
                raise RuntimeError('Native two-stage creation did not produce a nonempty skill in two calls')
            skill_path = case / 'SKILL.md'
            skill_path.write_text(creation.skill.content, encoding='utf-8')
            data = case / 'environment_input'
            write_json(data / 'public/mailbox.json', {'instance': 'M01-DANY-NATURAL-v1',
                         'messages': [question['initial_observation']['email']]})
            write_json(data / 'designer/answer_key.json', {'expected_priorities': {qid: answers[qid]}})
            (data / 'public/instruction.md').write_text(instruction, encoding='utf-8')
            options = argparse.Namespace(data=data, out=case / 'classification', policy_mode='hidden',
                task_instruction=data / 'public/instruction.md', skill=skill_path,
                base_url='http://127.0.0.1:18008/v1', model='Qwen3-4B', max_tokens=4096,
                timeout=600, api_key_env='MAILBENCH_API_KEY', enable_thinking=True, temperature=0.6, top_p=0.95)
            system, policy, _, examples = build_prompt(options)
            assert policy == examples == ''
            initial = OneStepEmailEnvironment(data).observation()
            assert initial == question['initial_observation']
            messages = [{'role': 'system', 'content': system},
                        {'role': 'user', 'content': '初始Observation：' + json.dumps(initial, ensure_ascii=False)}]
            prompt_tokens = len(tokenizer.apply_chat_template(messages, tokenize=True,
                                add_generation_prompt=True, enable_thinking=True))
            assert prompt_tokens + 4096 <= health['max_model_len']
            progress('test_classify', current=qid, completed=len(rows))
            summary = run(options)
            raw_path = options.out / 'raw_response.json'
            if raw_path.exists():
                raw = read_json(raw_path)
                content = raw['choices'][0]['message'].get('content') or ''
                reasoning, final = split_native_thinking(content)
                incomplete = '<think>' in content and '</think>' not in content
                if incomplete:
                    reasoning, final = content.split('<think>', 1)[-1], ''
                    (options.out / 'native_thinking_incomplete.txt').write_text(reasoning, encoding='utf-8')
                (options.out / 'separated_reasoning.txt').write_text(reasoning, encoding='utf-8')
                (options.out / 'separated_final_answer.txt').write_text(final, encoding='utf-8')
            expected = completion_payload('Qwen3-4B', messages, 4096, enable_thinking=True, temperature=0.6, top_p=0.95)
            assert read_json(options.out / 'request.json') == expected
            submitted = read_json(options.out / 'predictions.json')['items']
            if raw_path.exists() and incomplete:
                assert not submitted, 'Unclosed native reasoning must never become a submission'
            predicted = submitted[0]['priority'] if submitted else 'MISSING'
            row = {'id': qid, 'expected': answers[qid], 'predicted': predicted,
                   'correct': predicted == answers[qid], 'creation_calls': model.count-start_calls,
                   'classification_calls': 1, 'summary': summary, 'skill_sha256': sha(skill_path)}
        except Exception as error:
            row = {'id': qid, 'expected': answers[qid], 'predicted': 'MISSING', 'correct': False,
                   'creation_calls': model.count-start_calls,
                   'classification_calls': int((case / 'classification/request.json').exists()),
                   'error': f'{type(error).__name__}: {error}'}
            (case / 'error.txt').write_text(traceback.format_exc(), encoding='utf-8')
        assert tree_hashes(args.out / 'pyramid') == frozen
        rows.append(row)
        write_json(args.out / 'RESULTS_PARTIAL.json', {'items': rows})
        print(json.dumps({'event': 'case_complete', **row}, ensure_ascii=False), flush=True)
    write_json(args.out / 'RESULTS.json', {'items': rows})
    metrics = {'total': len(rows), 'correct': sum(r['correct'] for r in rows),
               'missing': sum(r['predicted'] == 'MISSING' for r in rows),
               'framework_calls': model.count,
               'classification_calls': sum(r['classification_calls'] for r in rows),
               'pyramid_unchanged': tree_hashes(args.out / 'pyramid') == frozen}
    metrics['accuracy'] = metrics['correct'] / len(rows)
    metrics['total_model_calls'] = metrics['framework_calls'] + metrics['classification_calls']
    metrics['prior_reused_calls'] = 1 if getattr(args, 'reuse_first_seed', None) else 0
    metrics['cumulative_actual_calls'] = metrics['total_model_calls'] + metrics['prior_reused_calls']
    write_json(args.out / 'METRICS.json', metrics)
    return metrics


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream', type=Path, required=True)
    parser.add_argument('--training', type=Path, required=True)
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--preflight-only', action='store_true')
    parser.add_argument('--reuse-first-seed', type=Path,
                        help='Preserve/reparse the first H01 output from the documented native parser failure')
    args = parser.parse_args(argv)
    args.upstream, args.out = args.upstream.resolve(), args.out.resolve()
    args.instruction = args.data / 'test30/public/instruction.md'
    revision = subprocess.check_output(['git', '-C', str(args.upstream), 'rev-parse', 'HEAD'], text=True).strip()
    dirty = subprocess.check_output(['git', '-C', str(args.upstream), 'status', '--porcelain'], text=True)
    assert revision == UPSTREAM_COMMIT and not dirty, 'Keep upstream pinned and unchanged'
    assert sha(args.training) == TRAIN_SHA
    sys.path.insert(0, str(args.upstream))
    import skill_pyramid
    from flow.agents.optimizer import SkillOptimizer
    from urllib.request import urlopen
    with urlopen('http://127.0.0.1:18008/health', timeout=8) as response:
        health = json.load(response)
    assert health['physical_gpu_index'] == 8
    assert health['cuda_visible_devices'] == 'GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8'
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    if args.preflight_only:
        print(json.dumps({'status': 'preflight_ok', 'model_calls': 0, 'python': sys.version,
                          'upstream_commit': revision, 'health': health}), flush=True)
        return
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / 'provenance').mkdir()
    shutil.copyfile(args.training, args.out / 'provenance/training_trajectories.jsonl')
    shutil.copyfile(args.instruction, args.out / 'provenance/instruction.md')
    shutil.copyfile(__file__, args.out / 'provenance/runner.py')
    write_json(args.out / 'provenance/model_health.json', health)
    write_json(args.out / 'MANIFEST.json', {'method': 'SkillPyramid_native_api_frozen_test',
        'upstream_commit': revision, 'upstream_unchanged': True, 'source': 'actual_model_api',
        'training_source': 'synthetic_correct_trajectories', 'training_sha256': TRAIN_SHA,
        'generation': GENERATION, 'effective_top_k': 20, 'physical_gpu_index': 8,
        'retrieval_backend': 'bm25', 'native_optimizer_default_retries': 1,
        'http_retries': 0, 'self_evolution_during_test': False,
        'true_policy_in_prompts': False, 'author_certificates_in_prompts': False,
        'test_labels_used_only_for_scoring': True,
        'native_seed_optimizer': True, 'native_build_pyramid': True,
        'native_two_stage_skill_create_per_test': True,
        'one_environment_submission_per_email': True,
        'adaptations': ['mail trajectory/protocol adapter', 'recording thinking transport',
                        'runtime labelled-skill/embedded-action-JSON parser disambiguation guard',
                        'existing one-step classification harness', 'test pyramid frozen by user request'],
        'python': sys.version, 'upstream_declared_python': '>=3.11',
        'runtime_compatibility_note': 'Source imports run in existing cll Python3.10; no package metadata edited or new venv.'})
    model = NativeModel(args.out / 'model_calls', tokenizer, health['max_model_len'])
    config = make_config(args.upstream, args.out)
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
    started = time.time()

    def progress(stage, **details):
        event = {'stage': stage, 'framework_calls': model.count,
                 'elapsed_seconds': round(time.time()-started, 2), **details}
        write_json(args.out / 'PROGRESS.json', event)
        print(json.dumps(event), flush=True)
    try:
        frozen = build_training(args, model, config, progress)
        metrics = evaluate(args, model, config, frozen, health, tokenizer, progress)
        progress('complete', metrics=metrics)
        write_json(args.out / 'ARTIFACT_SHA256.json', tree_hashes(args.out))
        archive = shutil.make_archive(str(args.out), 'zip', root_dir=args.out.parent, base_dir=args.out.name)
        print(json.dumps({'archive': archive, 'sha256': sha(archive)}), flush=True)
    except BaseException as error:
        progress('failed', error=f'{type(error).__name__}: {error}')
        (args.out / 'ERROR.txt').write_text(traceback.format_exc(), encoding='utf-8')
        raise


if __name__ == '__main__':
    main()

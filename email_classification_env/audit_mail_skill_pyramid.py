"""Offline artifact audit; never calls a model or modifies generated skills."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def split(raw):
    choice = raw['choices'][0]
    content = choice['message'].get('content') or ''
    if '</think>' in content:
        thought, final = content.rsplit('</think>', 1)
        return thought.removeprefix('<think>').strip(), final.strip(), True
    if '<think>' in content:
        return content, '', False
    return choice['message'].get('reasoning_content') or '', content.strip(), True


def main():
    root = Path(sys.argv[1])
    manifest = load(root / 'MANIFEST.json')
    assert manifest['source'] == 'actual_model_api'
    assert manifest['self_evolution_during_test'] is False
    assert manifest['upstream_commit'] == 'a0284bda729284c843f0caaba412bfca2d445947'
    assert sha(root / 'provenance/training_trajectories.jsonl') == manifest['training_sha256']
    frozen = load(root / 'FROZEN_PYRAMID.json')
    current = {p.relative_to(root / 'pyramid').as_posix(): sha(p)
               for p in sorted((root / 'pyramid').rglob('*')) if p.is_file()}
    assert current == frozen['files']
    if (root / 'ARTIFACT_SHA256.json').exists():
        for path, digest in load(root / 'ARTIFACT_SHA256.json').items():
            assert sha(root / path) == digest, path
    phases, status_counts, token_counts = Counter(), Counter(), []
    calls = []
    for folder in sorted((root / 'model_calls').iterdir()):
        if not folder.is_dir():
            continue
        status = load(folder / 'status.json')
        request = load(folder / 'request.json')
        assert request['model'] == 'Qwen3-4B'
        assert request['temperature'] == 0.6 and request['top_p'] == 0.95
        assert request['max_tokens'] == 4096
        assert request['chat_template_kwargs']['enable_thinking'] is True
        assert status['source'] == 'actual_model_api'
        phases[status['phase']] += 1
        status_counts[status['status']] += 1
        record = {'number': status['number'], 'phase': status['phase'], 'status': status['status']}
        raw_path = folder / 'raw_response.json'
        if raw_path.exists():
            raw = load(raw_path)
            thinking, final, closed = split(raw)
            assert (folder / 'final.txt').read_text(encoding='utf-8') == final
            assert (folder / 'native_thinking.txt').read_text(encoding='utf-8') == thinking
            if status['status'] == 'complete':
                assert closed and final and raw['choices'][0]['finish_reason'] == 'stop'
            runtime = raw['local_runtime']
            assert runtime['physical_gpu_index'] == 8 and runtime['enable_thinking'] is True
            token_counts.append(raw['usage']['completion_tokens'])
            record.update(finish_reason=raw['choices'][0]['finish_reason'], thinking_closed=closed,
                          usage=raw['usage'], response_sha256=sha(raw_path))
        calls.append(record)
    assert [c['number'] for c in calls] == list(range(1, len(calls)+1))
    training = [json.loads(line) for line in (root / 'provenance/training_trajectories.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(training) == 20
    for row in training:
        saved = load(root / 'training_inputs' / (row['id'] + '.json'))
        assert row['synthetic'] is True and row['is_real_model_rollout'] is False
        assert 'SYNTHETIC' in saved['task']['instruction']
        assert row['initial_observation'] == json.loads(saved['history'][0]['content'].split('\n', 1)[1])
        actor = json.loads(saved['history'][1]['content'])
        assert actor == {k: row['steps'][0][k] for k in ['thought', 'action']}
        optimized = load(root / 'seed_outputs' / (row['id'] + '.json'))
        assert optimized['content'].strip()
        assert optimized['metadata']['optimized_from_draft'] is True
        if row['id'] == 'H01' and (root / 'REUSED_CALLS.json').exists():
            reuse = load(root / 'REUSED_CALLS.json')
            assert reuse['actual_prior_calls'] == 1
            assert sha(root / 'reused_calls/H01/raw_response.json') == reuse['response_sha256']
            assert load(root / 'reused_calls/H01/status.json')['phase'] == 'seed/H01'
        else:
            assert phases['seed/' + row['id']] >= 1
    results = load(root / 'RESULTS.json')['items']
    questions = {row['id']: row for row in map(json.loads, (root / 'provenance/questions.jsonl').read_text(encoding='utf-8').splitlines())}
    answers = {row['id']: row['correct_label'] for row in load(root / 'provenance/answer_key.json')['answers']}
    test_audits = []
    for row in results:
        qid = row['id']
        case = root / 'tests' / qid
        assert row['expected'] == answers[qid]
        assert row['correct'] == (row['predicted'] == answers[qid])
        creation_calls = [c for c in calls if c['phase'] == f'test/{qid}/skill_create']
        assert len(creation_calls) == row['creation_calls']
        assert all(c['number'] > frozen['model_calls_after_build'] for c in creation_calls)
        stages = []
        for call in creation_calls:
            request = load(root / 'model_calls' / f'{call["number"]:05d}' / 'request.json')
            payload = json.loads(request['messages'][-1]['content'])
            stages.append(payload['stage'])
            assert json.loads(payload['initial_observation']) == questions[qid]['initial_observation']
        assert stages in [[], ['FRAMEWORK_CONSTRUCTION'], ['FRAMEWORK_CONSTRUCTION', 'DETAIL_INSTANTIATION']]
        raw_path = case / 'classification/raw_response.json'
        audit = {'id': qid, 'creation_stages': stages, 'predicted': row['predicted']}
        if raw_path.exists():
            raw = load(raw_path)
            thinking, final, closed = split(raw)
            submitted = load(case / 'classification/predictions.json')['items']
            assert len(submitted) <= 1
            assert load(case / 'classification/initial_observation.json') == questions[qid]['initial_observation']
            skill = (case / 'SKILL.md').read_bytes()
            assert (case / 'classification/frozen_skill.md').read_bytes() == skill
            assert (case / 'classification/frozen_context.md').read_bytes() == b''
            assert (case / 'classification/separated_final_answer.txt').read_text(encoding='utf-8') == final
            if not closed:
                assert not submitted and row['predicted'] == 'MISSING'
            if submitted:
                decision = json.loads(final.removeprefix('```json').removeprefix('```').removesuffix('```').strip())
                assert decision['action']['name'] == 'submit_priority'
                assert decision['action']['arguments']['priority'] == submitted[0]['priority'] == row['predicted']
            request = load(case / 'classification/request.json')
            assert request['temperature'] == 0.6 and request['top_p'] == 0.95 and request['max_tokens'] == 4096
            assert request['chat_template_kwargs']['enable_thinking'] is True
            assert raw['local_runtime']['physical_gpu_index'] == 8
            audit.update(thinking_closed=closed, usage=raw['usage'], response_sha256=sha(raw_path))
        test_audits.append(audit)
    metrics = load(root / 'METRICS.json')
    assert metrics['total'] == len(results) == 30
    assert metrics['correct'] == sum(row['correct'] for row in results)
    assert metrics['framework_calls'] == len(calls)
    assert metrics['classification_calls'] == sum(row['classification_calls'] for row in results)
    report = {'audit_source': 'offline_artifacts_only', 'new_model_calls': 0,
              'pyramid_files_frozen_and_verified': len(current),
              'native_success_optimizer_inputs_verified': 20,
              'metrics': metrics, 'phase_call_counts': dict(phases),
              'framework_status_counts': dict(status_counts), 'framework_calls': calls,
              'test_audits': test_audits, 'framework_output_token_range': [min(token_counts), max(token_counts)]}
    (root / 'LOCAL_AUDIT.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['framework_calls', 'test_audits']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

"""Generate one skill per training trace, concatenate all twenty, and test Boolean12."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import time
import traceback
from pathlib import Path

import run_boolean12_remaining_pipeline as shared
from run_boolean12_given_policy_thinking import archive


CONDITION = 'individual20skills'
INSTANCES = tuple(f'M{i:02d}' for i in range(1, 13))
SYSTEM = (
    '你是一名从已标注经验中归纳可复用技能的助手。请仅根据提供的一条邮件分类历史轨迹写一条简短skill。'
    '轨迹由人工构造，Action中的priority是正确标签，Thought和reason是解释材料，Observation是提交确认。'
    '提炼本案例支持的分类条件或注意事项，说明适用情境和对应类别。'
    '单条经验不足以确定完整组织政策，请保留证据的适用范围，不要补充经验未支持的其他类别规则。'
    '只输出1至3句skill正文，建议不超过120个汉字，不要复述完整邮件，不要输出其他内容。'
)


def messages_for_trace(line):
    return [{'role': 'system', 'content': SYSTEM},
            {'role': 'user', 'content': '以下是一条已标注邮件分类历史轨迹（JSONL）：\n' + line + '\n'}]


def combine_skills(folder):
    content = bytearray()
    entries = []
    for n in range(1, 21):
        ident = f'H{n:02d}'
        skill = folder / 'extraction/calls' / ident / 'SKILL.md'
        content.extend(f'## Skill {ident}\n\n'.encode('utf-8'))
        start = len(content)
        content.extend(skill.read_bytes())
        entries.append({'id': ident, 'start_byte': start, 'end_byte': len(content),
                        'skill_sha256': shared.sha(skill)})
        content.extend(b'\n\n')
    return bytes(content), entries


def process_start(pid):
    try:
        stat = (Path('/proc') / str(pid) / 'stat').read_text()
        return stat.rsplit(')', 1)[1].split()[19]
    except FileNotFoundError:
        return None


class GPUAvailability:
    def __init__(self, root, predecessor=None):
        self.root, self.predecessor = root, predecessor

    def wait(self, pipeline):
        while True:
            health = shared.checked_extraction_health(shared.BASE_URL, 8192)
            assert health['physical_gpu_index'] == 8
            server_pid = int(health['pid'])
            assert (Path('/proc') / str(server_pid)).stat().st_uid == os.getuid()
            output = subprocess.check_output([
                'nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader,nounits'], text=True)
            pids = [int(row.split(',')[1]) for row in output.splitlines()
                    if row.split(',')[0].strip() == shared.GPU]
            other = [pid for pid in pids if pid != server_pid]
            prior_active = (self.predecessor is not None and
                            process_start(self.predecessor['pid']) == self.predecessor['start'])
            if not other and not prior_active:
                return
            pipeline.progress(phase='waiting_for_gpu', current='waiting for GPU8 users',
                              gpu_processes_waiting_for=other, predecessor_active=prior_active)
            time.sleep(30)


class IndividualSkillsPipeline(shared.Pipeline):
    def __init__(self, *args, availability=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.condition = CONDITION
        self.availability = availability

    def progress(self, **extra):
        super().progress(total=360, **extra)

    def wait_for_gpu(self):
        if self.availability is not None:
            self.availability.wait(self)

    def case(self, folder, question, gold, context):
        if not (folder / 'case_ledger' / (question['id'] + '.json')).exists():
            self.wait_for_gpu()
        return super().case(folder, question, gold, context)

    def extraction(self, folder, actors_path):
        state_path = folder / 'EXTRACTION_STATE.json'
        if state_path.exists():
            state = shared.read_json(state_path)
            if state['status'] == 'complete':
                expected, _ = combine_skills(folder)
                assert (folder / 'SKILL.md').read_bytes() == expected
                assert shared.sha(folder / 'SKILL.md') == state['skill_sha256']
                return folder / 'SKILL.md'
            if state['status'] == 'failed':
                return None
            raise shared.UncertainCall('Extraction already started; inspect saved calls before any resume')
        lines = actors_path.read_text(encoding='utf-8').splitlines()
        assert [json.loads(line)['id'] for line in lines] == [f'H{n:02d}' for n in range(1, 21)]
        shared.save(state_path, {'status': 'started', 'started_at': shared.now(), 'method': CONDITION})
        failures = []
        for line in lines:
            ident = json.loads(line)['id']
            call = folder / 'extraction/calls' / ident
            assert not call.exists(), 'Each trace gets one independent generation'
            self.wait_for_gpu()
            self.progress(phase='extraction', current=ident)
            shared.freeze(call / 'trajectory.jsonl', (line + '\n').encode('utf-8'))
            messages = messages_for_trace(line)
            n = shared.token_count(self.tokenizer, messages, self.extraction_health['max_model_len'], 8192)
            request = shared.completion_payload('Qwen3-4B', messages, 8192, enable_thinking=True,
                                                temperature=.6, top_p=.95)
            shared.save(call / 'request.json', request)
            shared.save(call / 'status.json', {'status': 'started', 'attempt': 1, 'prompt_tokens': n})
            raw = shared.completion(self.extraction_base_url + '/chat/completions', 'Qwen3-4B', messages, 8192,
                                    os.environ.get('MAILBENCH_API_KEY', ''), 600,
                                    enable_thinking=True, temperature=.6, top_p=.95)
            shared.save(call / 'raw_response.json', raw)
            self.validate_extraction_runtime(raw)
            assert raw['usage']['prompt_tokens'] == n
            _, final, unclosed = shared.split_save(call, raw)
            complete = not unclosed and bool(final.strip()) and raw['choices'][0]['finish_reason'] == 'stop'
            if complete:
                shared.freeze(call / 'SKILL.md', final.encode('utf-8'))
            else:
                failures.append(ident)
            shared.save(call / 'status.json', {'status': 'complete' if complete else 'failed', 'attempt': 1,
                'prompt_tokens': n, 'finish_reason': raw['choices'][0]['finish_reason'], 'unclosed_thinking': unclosed,
                'request_sha256': shared.sha(call / 'request.json'), 'response_sha256': shared.sha(call / 'raw_response.json')})
        if failures:
            shared.save(state_path, {'status': 'failed', 'failed_trace_ids': failures,
                                    'actual_model_calls': 20, 'completed_at': shared.now()})
            return None
        combined, entries = combine_skills(folder)
        shared.freeze(folder / 'SKILL.md', combined)
        shared.save(folder / 'SKILL_INDEX.json', {'method': 'exact_concatenation_in_H01_to_H20_order',
            'entries': entries, 'combined_sha256': shared.sha(folder / 'SKILL.md'), 'combined_bytes': len(combined)})
        shared.save(state_path, {'status': 'complete', 'actual_model_calls': 20, 'completed_at': shared.now(),
                                'skill_sha256': shared.sha(folder / 'SKILL.md'), 'manual_edits': False})
        return folder / 'SKILL.md'

    def audit(self):
        tests = extraction_calls = 0
        for instance in INSTANCES:
            self.instance = instance
            source = self.data / 'instances' / instance
            folder = self.root / CONDITION / 'instances' / instance
            lines = (source / 'training20/trajectories.jsonl').read_text(encoding='utf-8').splitlines()
            for line in lines:
                call = folder / 'extraction/calls' / json.loads(line)['id']
                assert (call / 'trajectory.jsonl').read_bytes() == (line + '\n').encode('utf-8')
                request = shared.completion_payload('Qwen3-4B', messages_for_trace(line), 8192,
                                                    enable_thinking=True, temperature=.6, top_p=.95)
                assert shared.read_json(call / 'request.json') == request
                state = shared.read_json(call / 'status.json')
                assert state['attempt'] == 1 and state['status'] in ('complete', 'failed')
                assert state['request_sha256'] == shared.sha(call / 'request.json')
                assert state['response_sha256'] == shared.sha(call / 'raw_response.json')
                raw = shared.read_json(call / 'raw_response.json')
                self.validate_extraction_runtime(raw)
                _, final, unclosed = shared.split_save(call, raw)
                if state['status'] == 'complete':
                    assert not unclosed and (call / 'SKILL.md').read_bytes() == final.encode('utf-8')
                extraction_calls += 1
            state = shared.read_json(folder / 'INSTANCE_STATE.json')
            if state['status'] == 'extraction_failed':
                assert shared.read_json(folder / 'EXTRACTION_STATE.json')['status'] == 'failed'
                assert not list((folder / 'case_ledger').glob('*.json'))
                continue
            combined, entries = combine_skills(folder)
            assert (folder / 'SKILL.md').read_bytes() == combined
            assert shared.read_json(folder / 'SKILL_INDEX.json')['entries'] == entries
            answers = {a['id']: a for a in shared.read_json(source / 'test30/author/answer_key.json')['answers']}
            policy = shared.read_json(source / 'author/policy.json')
            for q in map(json.loads, (source / 'test30/public/questions.jsonl').read_text(encoding='utf-8').splitlines()):
                gold = answers[q['id']]['correct_label']
                assert shared.classify(answers[q['id']]['features'], policy) == gold
                options = self.options(folder, q, gold, folder / 'SKILL.md')
                ledger = shared.read_json(folder / 'case_ledger' / (q['id'] + '.json'))
                assert ledger['status'] == 'complete' and ledger['attempt'] == 1
                for name, digest in ledger['file_sha256'].items():
                    assert shared.sha(options.out / name) == digest
                self.audit_case(options, self.expected_request(options, q['initial_observation']), q, gold, ledger['result'])
                tests += 1
        assert extraction_calls == 240
        result = {'passed': True, 'classification_calls': tests, 'extraction_calls': extraction_calls,
                  'individual_trace_inputs_verified': 240, 'all_skill_bytes_in_test_context_verified': True}
        shared.save(self.root / 'LOCAL_AUDIT.json', result)
        return result


def watch(root, pid):
    while True:
        p = root / 'progress.json'
        d = shared.read_json(p) if p.exists() else {}
        print('\x1b[H\x1b[2JBoolean12 | twenty independent skills per instance\n'
              f"Phase {d.get('phase', 'preparing')} | {d.get('instance', '')} | {d.get('current', '')}\n"
              f"Extraction {d.get('extraction_calls', 0)}/240 | Tests {d.get('completed', 0)}/360\n"
              f"Correct {d.get('correct', 0)} | Missing {d.get('missing', 0)} | Skipped {d.get('skipped', 0)}", flush=True)
        if (root / 'COMPLETE.json').exists():
            print((root / 'SUMMARY.md').read_text(encoding='utf-8'), flush=True)
            return
        if not Path(f'/proc/{pid}').exists():
            print('Driver exited. Inspect COMPLETE.json or STOPPED.txt.', flush=True)
            return
        time.sleep(3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--check-only', action='store_true')
    parser.add_argument('--wait-for-pid', type=int)
    parser.add_argument('--watch-pid', type=int)
    args = parser.parse_args()
    root = args.out.resolve()
    if args.watch_pid:
        watch(root, args.watch_pid)
        return
    bench = Path(__file__).resolve().parents[1]
    data = (bench / 'data/boolean12_v2').resolve()
    assert root.parent == Path('/media/chenzhipeng/cll/email_classification_env/bench_runs')
    assert not root.exists(), 'Use a fresh result directory'
    shared.check_sources(data)
    health = shared.checked_extraction_health(shared.BASE_URL, 8192)
    assert health['physical_gpu_index'] == 8
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(health['model_path'], local_files_only=True, trust_remote_code=False)
    counts = {}
    for instance in INSTANCES:
        rows = (data / 'instances' / instance / 'training20/trajectories.jsonl').read_text(encoding='utf-8').splitlines()
        assert [json.loads(row)['id'] for row in rows] == [f'H{n:02d}' for n in range(1, 21)]
        counts[instance] = [shared.token_count(tokenizer, messages_for_trace(row), health['max_model_len'], 8192) for row in rows]
    predecessor = None
    if args.wait_for_pid:
        start = process_start(args.wait_for_pid)
        if start is not None:
            predecessor = {'pid': args.wait_for_pid, 'start': start}
    manifest = {'condition': CONDITION, 'planned_extraction_calls': 240, 'planned_classification_calls': 360,
        'individual_generation_prompt': SYSTEM, 'extraction_input_tokens': counts,
        'source': 'cpu_tokenizer_preflight', 'model_calls_in_preflight': 0, 'service_health': health,
        'test_generation': shared.GENERATION, 'extraction_generation': {**shared.GENERATION, 'max_output_tokens': 8192},
        'dataset_file_hashes_sha256': shared.sha(data / 'FILE_HASHES.json'), 'wait_for_process': predecessor,
        'gpu_policy': 'wait until predecessor exits and only our existing service occupies GPU8'}
    if args.check_only:
        print(json.dumps(manifest, ensure_ascii=False), flush=True)
        return
    root.mkdir()
    try:
        shared.save(root / 'manifest.json', {**manifest, 'source': 'actual_model_api_plan', 'created_at': shared.now()})
        for file in (Path(__file__), Path(shared.__file__)):
            shared.freeze(root / 'provenance' / file.name, file.read_bytes())
        shared.freeze(root / 'provenance/support_SOURCE_HASHES.json', (shared.SUPPORT / 'SOURCE_HASHES.json').read_bytes())
        pipeline = IndividualSkillsPipeline(data, root, None, None, tokenizer, health,
            extraction_base_url=shared.BASE_URL, extraction_health=health,
            availability=GPUAvailability(root, predecessor))
        for instance in INSTANCES:
            pipeline.instance = instance
            pipeline.instance_run()
        metrics = pipeline.condition_summary(CONDITION)
        audit = pipeline.audit()
        total = metrics['evaluated_questions']
        accuracy = metrics['accuracy_after_successful_extraction']
        rendered = f'{accuracy:.2%}' if accuracy is not None else 'no successful extraction'
        text = ('# Boolean12 independent twenty-skill condition\n\n'
                f"Correct {metrics['correct']}/{total}, accuracy {rendered}.\n\n"
                f"Test missing {metrics['missing_submissions']}; extraction-failed instances "
                f"{metrics['extraction_failed_instances']}.\n\n"
                'Twenty independently generated final texts per instance were concatenated in H01–H20 order. '
                'Extraction used 8192 output tokens, tests used 4096, native thinking enabled.\n')
        shared.freeze(root / 'SUMMARY.md', text.encode('utf-8'))
        pipeline.progress(status='packaging', phase='archive', current='offline audit passed')
        bundle = archive(root, 'boolean12_individual20skills.zip')
        shared.save(root / 'COMPLETE.json', {'status': 'complete', 'completed_at': shared.now(),
            'audit_passed': audit['passed'], 'actual_tests': total, 'all_360_tested': total == 360, 'archive': bundle})
        pipeline.progress(status='complete', phase='complete', current='experiment finished')
    except BaseException:
        (root / 'STOPPED.txt').write_text(traceback.format_exc(), encoding='utf-8')
        raise


if __name__ == '__main__':
    main()

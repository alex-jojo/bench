"""Official task protocol and checked edition-local data for the three native suites."""
import gzip
import hashlib
import importlib.util
import json
from functools import lru_cache
from pathlib import Path
import sys

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parent
if sys.path[0] != str(ROOT):
    sys.path.insert(0, str(ROOT))

from english_inputs import english_text
from offline_skill_pyramid.core import read, require, sha, tree, write

PROTOCOL = 'native_public_inputs_english_v2'
PUBLIC = STAGE / 'english_public_inputs.json.gz'
PUBLIC_SHA = '44cb03f9dd04b7694cd92a5937bd118af4a2dbc1ba6e525986de14e7d91ae863'
SEED_HASHES = STAGE / 'english_seed_hashes.json'
SEED_SHA = 'd3e50b162d24c66cba122ac37641c306108e99dccfa8cde4fc3963ce0837aa77'
PREFIX = {'pr01_suite': 'PR', 'puzzle': 'P', 'workflow_dependency': 'W'}

def local(path):
    path = Path(path).resolve(strict=True)
    if not path.is_relative_to(ROOT):
        raise ValueError(f'Input outside this English edition: {path}')
    return path


@lru_cache(maxsize=1)
def public_inputs():
    data = local(PUBLIC).read_bytes()
    require(hashlib.sha256(data).hexdigest() == PUBLIC_SHA, 'English public snapshot checksum differs')
    index = json.loads(gzip.decompress(data))
    require(index['schema'] == PROTOCOL and set(index['suites']) == set(PREFIX), 'Unknown public snapshot')
    for env, prefix in PREFIX.items():
        letter = 'Q' if env == 'pr01_suite' else 'T'
        require(set(index['suites'][env]) == {f'{prefix}{i:02}/{letter}{q:02}' for i in range(1,13) for q in range(1,13)}, f'Incomplete public snapshot: {env}')
    return index['suites']


@lru_cache(maxsize=1)
def seed_hashes():
    data = local(SEED_HASHES).read_bytes()
    require(hashlib.sha256(data).hexdigest() == SEED_SHA, 'English seed index checksum differs')
    return json.loads(data)


def seed(env,iid):
    folder = local(ROOT / 'storage/skill_pyramid/english_seeds_v1' / env / 'prepared/groups' / env / iid / 'collection')
    prefix = f'{env}/{iid}/collection/'
    expected = {name[len(prefix):]: h for name,h in seed_hashes().items() if name.startswith(prefix)}
    for path in folder.rglob('*'):
        local(path)
    require(len(expected)==20 and tree(folder)==expected, f'{env}/{iid}: changed English seed files')
    return folder


def item_for(env,iid):
    require(env in PREFIX and iid in {f'{PREFIX[env]}{i:02}' for i in range(1,13)}, f'Unknown instance: {env}/{iid}')
    out = {'environment':env, 'instance':iid, 'key':f'{env}/{iid}'}
    if env == 'workflow_dependency':
        out['data'] = str(local(ROOT / 'workshop_suite12_gpu6_20261109_v1/data'))
    else:
        from skill_experiments.__main__ import load_config
        config_name = 'pr01_af_twelve.example' if env == 'pr01_suite' else 'puzzle'
        config = load_config(local(ROOT / 'skill_experiments/configs' / f'{config_name}.json'))
        require(config['environment']==env and iid in config['instances'], f'Invalid config for {env}/{iid}')
        out.update(data=str(local(config['data'])), prompt_dir=str(local(config['prompt_dir'])))
    return out


def adapter_for(item):
    env = item['environment']
    require(item_for(env,item['instance']) == item, 'Only canonical English edition inputs are accepted')
    if env != 'workflow_dependency':
        from skill_experiments.adapters import create_adapter
        return create_adapter(env, item['data'], item['prompt_dir'])
    runtime = local(ROOT / 'workshop_suite12_gpu6_20261109_v1/runtime')
    sys.path.insert(0, str(runtime))
    try:
        from suite_adapter import SuiteAdapter
        from workshop import Episode
        for name in ('suite_adapter','workshop'):
            require(Path(sys.modules[name].__file__).resolve() == runtime / f'{name}.py', f'Wrong English workflow runtime: {name}')
        return SuiteAdapter(item['data'])
    finally:
        sys.path.pop(0)


def frozen_public(item, qid):
    return public_inputs()[item['environment']][item['instance']+'/'+qid]


def verified_public(adapter, item, question):
    expected = frozen_public(item, question['id'])
    actual = task_inputs(adapter,item,question)
    require(actual==expected, f"{item['key']}/{question['id']}: official English public input differs")
    for field in actual.values():
        english_text(field)
    return expected

# Preserved official task and scoring algorithms.
def task_inputs(adapter, item, question):
    """Public current-task input only; references and hidden backend state excluded."""
    env, iid = item["environment"], item["instance"]
    episode = adapter.session(iid, question)
    messages = episode.messages("none", "")
    context = "# " + env + " environment\n" + messages[0]["content"]
    observation = messages[1]["content"]
    if env == "mail_mixed" and adapter.bool_protocol:
        query = "Classify this email and return one JSON label."
        actions = json.dumps({"allowed_values_for_label": ["P0", "P1", "P2", "P3"]})
    elif env == "mail_mixed":
        query = "Classify the current business email under this instance's convention and submit_priority once."
        actions = json.dumps({"name": "submit_priority", "arguments": {"email_id": "current email ID", "priority": "P0|P1|P2|P3", "reason": "brief string"}}, ensure_ascii=False)
    elif env == "puzzle":
        query = "Predict the complete nine-cell board after the specified single click using this instance's glyph rules."
        actions = json.dumps({"submission": {"next_state": "nine binary characters in A-I order", "reason": "optional string"},
                              "interaction": "Exactly one prediction submission; no click or exploration tool."})
    elif env == "pr01_suite":
        query = "Review this supplier application: determine applicable checks, inspect their materials, and submit an evidence-grounded report."
        actions = json.dumps(json.loads(observation)["tools"], ensure_ascii=False)
    else:
        query = "Complete the stated work order with a valid minimal workflow, reusing supplied outputs and inferring fixed processing dependencies."
        actions = json.dumps(json.loads(observation)["tools"], ensure_ascii=False)
    return {"query": query, "context": context, "initial_observation": observation, "action_space": actions}


def execute_case(adapter, item, question, context, recorded, folder, state, check):
    iid, qid = item["instance"], question["id"]
    episode = adapter.session(iid, question)
    messages, steps = episode.messages("skill", context), []
    for number in range(1, episode.max_calls + 1):
        check()
        require(sha(folder / "TASK_SKILL.md") == read(folder / "TASK_SKILL_FROZEN.json")["sha256"], "Task skill changed")
        state.update(key=item["key"], phase="test", case=qid, step=number, status="running")
        result = recorded.generate(messages, recorded.settings.test_tokens,
            {"endpoint": "test", "condition": "skill_pyramid", "environment": item["environment"],
             "instance": iid, "phase": "test", "case": qid, "step": number})
        transition = episode.step(result.final, usable=result.closed)
        steps.append({"step": number, "call_folder": recorded.calls[-1]["folder"], "final": result.final, **transition})
        write(folder / "STEPS.json", steps)
        response = (episode.observation_message(transition["observation"]) if hasattr(episode, "observation_message") else
                    "Observation:\n" + json.dumps(transition["observation"], ensure_ascii=False))
        messages.extend([{"role": "assistant", "content": result.final}, {"role": "user", "content": response}])
        if episode.done:
            break
    require(episode.done, "Environment did not terminate within its call budget")
    grade = episode.grade()
    row = {"key": item["key"], "id": qid, "status": "complete", "tested": True,
           "success": grade.get("success", grade.get("task_success", False)), "grade": grade,
           "model_calls": len(steps), "format_errors": sum(s["parse_error"] is not None for s in steps)}
    write(folder / "RESULT.json", row)
    return row

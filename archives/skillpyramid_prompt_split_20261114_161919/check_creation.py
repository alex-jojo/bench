"""CPU-only verification of public English input, authoring and first execution messages."""
import argparse
import json
from pathlib import Path

import english_driver as driver
from offline_skill_pyramid.english_inputs import english_messages
from creation_inputs import make_creation_inputs


def check(env, manifest=None):
    if manifest:
        if manifest.get('input_protocol') != driver.PROTOCOL or manifest.get('public_snapshot_sha256') != driver.PUBLIC_SHA or manifest.get('seed_index_sha256') != driver.SEED_SHA:
            raise ValueError('Only English-edition manifests may be checked')
        if len(manifest.get('tasks',[])) != 12:
            raise ValueError('Incomplete English run manifest')
    result = {'environment':env,'instances':0,'validated_inputs':0,'verified_seeds':0,'validated_formal_requests':0}
    for n in range(1,13):
        iid=f'{driver.PREFIX[env]}{n:02}'
        item=driver.item_for(env,iid)
        seed=driver.seed(env,iid)
        adapter=driver.adapter_for(item)
        qs = list(adapter.questions(iid))
        ids = [f"{'Q' if env=='pr01_suite' else 'T'}{i:02}" for i in range(1,13)]
        driver.require(sorted(q['id'] for q in qs)==ids, f'Unexpected cases: {env}/{iid}')
        if manifest:
            task, = [t for t in manifest['tasks'] if t['item']['instance']==iid]
            driver.require(task['item']==item and Path(task['seed']).resolve()==seed and task['question_ids']==ids, f'{env}/{iid}: saved English inputs differ')
        for q in qs:
            public=driver.verified_public(adapter,item,q)
            new=make_creation_inputs(driver,adapter,item,q,public)
            driver.require(set(public)==set(new) and new['query']==public['query'] and new['action_space']==public['action_space'], 'English authoring protocol changed')
            execution=adapter.session(iid,q).messages('skill','English audit placeholder.')
            driver.require(english_messages(execution)==execution,'Formal execution messages changed during language validation')
            result['validated_inputs']+=1
            result['validated_formal_requests']+=1
        result['instances']+=1
        result['verified_seeds']+=20
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifests',nargs='*',type=Path)
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.manifests:
        manifests=[json.loads((p/'MANIFEST.json' if p.is_dir() else p).read_bytes()) for p in args.manifests]
        suites=[check(m['environment'],m) for m in manifests]
    else:
        suites=[check(env) for env in driver.PREFIX]
    if len({s['environment'] for s in suites})!=len(suites):
        raise ValueError('Duplicate suites')
    result={'ok':True,'actual_model_calls':0,'suites':suites}
    for key in ('verified_seeds','validated_inputs','validated_formal_requests'):
        result[key]=sum(s[key] for s in suites)
    output=json.dumps(result,indent=2)+'\n'
    if args.out:
        args.out.write_text(output,encoding='utf-8')
    print(output,end='')


if __name__=='__main__':
    main()

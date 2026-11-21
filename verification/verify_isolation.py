"""Confirm default benchmark inputs still work when the Chinese archive is inaccessible."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
import runpy
import sys
import tempfile

repo=Path(__file__).resolve().parents[1]
archive=Path('/media/chenzhipeng/cll/bench_chinese_archive_20261115')
old_archive=Path('/media/chenzhipeng/cll/email_classification_env/archives/bench_prompt_english_20261115')
old_locator=repo/'storage/archives/bench_prompt_english_20261115'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--fixtures-only',action='store_true')
    args=parser.parse_args()
    planned_root=Path.cwd().resolve()
    if planned_root != repo:
        raise ValueError('Run from the benchmark root')
    if os.path.lexists(old_locator):
        raise ValueError('An archive alias is still present in bench')
    blocked=[]
    calls=Counter()
    forbidden=[archive,old_archive,old_locator,repo/'archives/2026-11-20_br01_business_lookup']
    # New evaluations must not open old model requests to assemble an input.
    old_runs=(repo/'results').resolve()
    absolute_paths={}
    def on_event(event,values):
        if event not in {'open','os.scandir','os.listdir','os.chdir'} or not values or not isinstance(values[0],(str,bytes)):
            return
        key=os.path.abspath(os.fsdecode(values[0]))
        resolved=absolute_paths.get(key)
        if resolved is None:
            resolved=Path(os.path.realpath(key))
            absolute_paths[key]=resolved
        if any(base==resolved or base in resolved.parents for base in forbidden) or (
                old_runs in resolved.parents and resolved.name in {'request.json','CREATION_INPUT.json','raw_response.json'}):
            blocked.append(str(resolved))
            raise PermissionError('Retired benchmark input: '+str(resolved))
        calls[event]+=1
    sys.addaudithook(on_event)
    with tempfile.TemporaryDirectory(prefix='english-isolation-') as temp:
        report=Path(temp)/'suite.json'
        check=repo/'verification/verify_release.py'
        sys.argv=[str(check),'--out',str(report)]
        if args.fixtures_only:
            sys.argv.append('--fixtures-only')
        try:runpy.run_path(str(check),run_name='__main__')
        except SystemExit as e:
            if e.code not in (0,None):raise
        suite=json.loads(report.read_bytes())['environments']
    assert not blocked and len(suite)==11 and all(v['passed'] and v['han_violations']==0 for v in suite.values())
    counts={k:dict(questions=v['counts']['public_question'],training=v['counts']['training']) for k,v in suite.items()}
    result={'entry':str(planned_root),'archive_reads_or_enumerations':len(blocked),'checked_suites':counts,
            'questions':sum(v['questions'] for v in counts.values()),'training':sum(v['training'] for v in counts.values()),
            'model_calls':0,'passed':True}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
if __name__=='__main__': main()

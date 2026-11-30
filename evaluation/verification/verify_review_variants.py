"""Run against the English release root without making any model calls."""
import json
import re
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
if sys.argv[1:] == ['xy']:
    runtime = ROOT / 'tasks/multi_select/supplier-review/editions/pr01_xy_english/runtime'
    sys.path.insert(0, str(runtime))
from skill_experiments.adapters import create_adapter

def check(v):
    s=json.dumps(v,ensure_ascii=False)
    match=re.search(r'[\u3400-\u9fff]',s)
    if match: raise AssertionError(s[max(0,match.start()-80):match.end()+120])

def verify(a):
    n=t=0
    for i in a.instances():
        for row in a.training(i):
            check(a.analysis_messages(row))
            t+=1
        check(a.induction_messages(i))
        refs=[('none',''),('rules',a.complete_rules(i)),('experiences',a.experiences(i)),('skill','Use the evidence in the current task.')]
        for q in a.questions(i):
            ep=a.session(i,q)
            for kind,ctx in refs: check(ep.messages(kind,ctx))
            if a.name.startswith('pr01'):
                app=q['initial']['application']['application_id']
                checks=[]
                for c in sorted(ep.env._required()):
                    cmd={'tool':'inspect','arguments':{'application_id':app,'check_id':c}}
                    ev=ep.step(json.dumps(cmd))
                    check(ev)
                    ob=ev['observation']['observation']
                    checks.append(dict(check_id=c,finding=ob['finding'],evidence_id=ob['evidence_id']))
                dec='approve' if all(x['finding']=='consistent' for x in checks) else 'request_changes'
                ep.step(json.dumps({'tool':'submit_report','arguments':{'application_id':app,'report':{'checks':checks,'decision':dec}}}))
                assert ep.grade()['success'],(i,q['id'])
            n+=1
    return dict(questions=n,training=t)

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='xy':
        print(verify(create_adapter('pr01_suite', ROOT / 'storage/datasets/pr01_xy_en')))
    else:
        for name,p in [('pr01_suite','storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data'),('pr01_legacy_eight','storage/datasets/pr01_single_en')]:
            print(name,p,verify(create_adapter(name,ROOT / p)))

"""Unabridged action/observation JSON, with common initial instructions written once."""
from copy import deepcopy
import json

def interaction_experiences(rows):
    common_keys=('environment','request','tool_call_budget','protocol')
    common={k:deepcopy(rows[0]['initial'][k]) for k in common_keys}
    assert all(all(r['initial'][k]==common[k] for k in common_keys) for r in rows)
    records=[]
    for original in rows:
        r=deepcopy(original)
        r['initial']={k:v for k,v in r['initial'].items() if k not in common_keys}
        records.append(r)
    value={'record_provenance':'Designer-authored action scripts actually replayed through the environment. No model reasoning is present.',
           'reading_instructions':'The common initial instructions apply to every independent trajectory. Each trajectory supplies its own full application. All tool-call arguments and complete tool responses are written directly at their step, without observation lookups or an applicability-label table. State resets between records. Historical reward and terminal outcomes are recorded for learning.',
           'common_initial_instructions':common,'trajectories':records}
    return json.dumps(value,ensure_ascii=False,separators=(',',':'))

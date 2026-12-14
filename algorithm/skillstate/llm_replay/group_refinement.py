"""Event-local candidate provenance, regression evidence and run accounting."""
from collections import Counter, defaultdict
from copy import deepcopy
from threading import Lock

from jsonschema import Draft7Validator

from ..python_replay import l2_refinement as baseline
from .event_family import digest, event_family
from .replay import historical_evidence

VERSION = 'event_conditioned_llm_v8_reference_bound_actions'
OVERRIDE_INSTRUCTIONS = """Default each rule's overrides to []. Add another rule's ID only if both rules can
apply to the same concrete action (including its arguments) in the same pre-action state,
their predictions compete, and the observations support using this rule's prediction.
For example, pack(d) and pack(e) are separate calls even when both items are needed in
one order. Leave overrides empty between them. For a single-label decision, two rules
can compete when both match the same input and choose different labels."""
SCOPE = """Write a complete policy for the indicated event family. Use the concrete arguments
and all supplied L1 cards. Contrast outcomes for the same action, naming the particular
observed channel that supports or contradicts a claim. Different effects can support the
same prediction. Distinguish applicability from outcome. Only facts available before
this action may be conditions. Preserve uncertainty in unresolved. Do not infer a sequence
of operations. Each concrete_event_counts entry gives a state ID, concrete event ID and
multiplicity for a normalized action. Return the complete policy including unresolved items."""


def signature(base, family, proposal, reflection, schema, factory, folder, *, evidence_guide=baseline.STATE_EVIDENCE):
    settings = vars(factory(folder / 'count').settings)
    return digest([VERSION, base, family, proposal, evidence_guide, reflection, schema, settings])


def candidate_validator(family, cards, schema):
    validator = Draft7Validator(schema)

    def validate(value):
        error = next(validator.iter_errors(value), None)
        if error:
            raise ValueError(f'Invalid family policy at {list(error.path)}: {error.message}')
        if any(event_family(r['event']) != family for r in value['rules']):
            raise ValueError('Rule action is outside this event family')
        # An event with no possible competitor has exactly one admissible priority list.
        by_id = {r['id']: r for r in value['rules']}
        rules = []
        for rule in value['rules']:
            if rule['overrides'] and not baseline.compatible_override_ids(rule, by_id):
                rule = {**rule, 'overrides': []}
            rules.append(rule)
        value = {**value, 'rules': rules}
        # The shared validator normalizes citations in place. Never publish that copy.
        baseline.validate_policy(deepcopy(value), cards)
        return value

    return validate


def edit_targets(payload):
    rules = {r['id'] for r in payload['candidate']['rules']}
    targets = set()
    additions = {}
    for row in payload['failures']:
        for a in row['assessments']:
            if a['overridden_by'] or a['applies'] == 'no':
                continue
            if a['verdict'] != 'support' or row['verdict'] == 'unknown':
                targets.add(a['rule_id'])
        if all(a['applies'] == 'no' for a in row['assessments']):
            bid = row['bucket_id']
            if bid not in additions:
                new_id = 'new-' + bid
                while new_id in rules:
                    new_id += '-new'
                additions[bid] = new_id
                rules.add(new_id)
    targets.update(entry['rule_id'] for entry in payload['support_regressions']
                   if entry['current_rule'] is not None)
    return {'editable_rule_ids': sorted(targets), 'new_rule_ids_by_uncovered_bucket': additions}


def reflection_edit(payload, schema):
    policy = payload['candidate']
    targets = payload['editable_rule_ids']
    additions = payload['new_rule_ids_by_uncovered_bucket']
    slot_ids = [*targets, *additions.values()]
    rule_schema = schema['properties']['rules']['items']
    wire = baseline.object_schema({rid: {'$ref': '#/definitions/ruleEdit'} for rid in slot_ids})
    wire['definitions'] = {'ruleEdit': {'anyOf': [rule_schema, {'type': 'null'}]}}

    def apply(edits):
        for rid, rule in edits.items():
            if rule is not None and rule['id'] != rid:
                raise ValueError(f'Edit for {rid} must preserve its ID')
        rules = [edits.get(r['id'], r) for r in policy['rules']]
        rules.extend(edits[rid] for rid in additions.values())
        unresolved = list(policy['unresolved'])
        unresolved.extend(f'Rule {rid} was withdrawn after training replay.' for rid in targets if edits[rid] is None)
        return {'rules': [r for r in rules if r is not None], 'unresolved': unresolved}

    return wire, apply


def repair_fields(context, cards, policy, error):
    rules = {r['id']: r for r in policy['rules']}
    bucket_ids = [c['bucket_id'] for c in cards]
    properties = {}
    for rid, names in error.fields.items():
        fields = {}
        for name in names:
            choices = baseline.compatible_override_ids(rules[rid], rules) if name == 'overrides' else bucket_ids
            fields[name] = ({'type': 'array', 'items': {'type': 'string', 'enum': choices}} if choices
                            else {'type': 'array', 'maxItems': 0})
        properties[rid] = baseline.object_schema(fields)
    wire = baseline.object_schema(properties)
    evidence = {'validation_error': str(error), 'editable_fields': error.fields, 'rules': policy['rules'],
                'l1_cards': cards}
    instruction = ('Return only the named fields of the indicated rules as a JSON object keyed by rule ID. '
                   'Use the evidence to resolve the validation error.')
    if any('overrides' in names for names in error.fields.values()):
        instruction += '\n' + OVERRIDE_INSTRUCTIONS
    prompt = baseline.messages(context, instruction, evidence)

    def apply(fields):
        return {**policy, 'rules': [{**r, **fields.get(r['id'], {})} for r in policy['rules']]}

    return prompt, wire, apply


def pair_regressions(previous, current):
    old = {r['id']: r for r in previous['policy']['rules']}
    new = {r['id']: r for r in current['policy']['rules']}
    lost = {}
    for before, after in zip(previous['report']['records'], current['report']['records'], strict=True):
        if before['record_id'] != after['record_id']:
            raise ValueError('Mismatched record IDs in successive rounds')
        verdicts = {a['rule_id']: a['verdict'] for a in after['assessments']}
        for a in before['assessments']:
            rid = a['rule_id']
            label = verdicts.get(rid, 'removed')
            if a['verdict'] == 'support' and label != 'support':
                lost.setdefault(rid, {})[before['record_id']] = label
    return [dict(rule_id=rid, previous_rule=old[rid], current_rule=new.get(rid), lost_records=rows)
            for rid, rows in lost.items()]


def operational_policy(selected, candidates):
    """Keep directly contradicted predictions out of the solver's instructions."""
    def claim(rule):
        return digest([rule['event'], rule['when'], rule['result']])

    witnesses = defaultdict(set)
    prior_conflicts = defaultdict(set)
    before_selection = True
    for candidate in candidates:
        claims = {r['id']: claim(r) for r in candidate['policy']['rules']}
        for row in candidate['report']['records']:
            for a in row['assessments']:
                if a['verdict'] == 'conflict':
                    witnesses[claims[a['rule_id']]].add(row['record_id'])
                    if before_selection:
                        prior_conflicts[a['rule_id']].add(row['record_id'])
        if candidate is selected:
            before_selection = False

    policy = selected['policy']
    rules = policy['rules']
    claims = {r['id']: claim(r) for r in rules}
    withheld = {}
    while rules:
        priority = baseline.override_closure(rules)
        rejected = defaultdict(list)
        for row in selected['report']['records']:
            shadowed = set()
            for a in row['assessments']:
                if a['rule_id'] in priority and a['applies'] == 'yes':
                    shadowed.update(priority[a['rule_id']])
            for a in row['assessments']:
                rid = a['rule_id']
                if rid not in priority or rid in shadowed:
                    continue
                record_id = row['record_id']
                unresolved = (record_id in prior_conflicts[rid] and a['applies'] != 'no'
                              and a['verdict'] == 'unknown')
                if record_id in witnesses[claims[rid]] or unresolved:
                    rejected[rid].append(row['record_id'])
        if not rejected:
            break
        withheld.update(rejected)
        rules = [{**r, 'overrides': [rid for rid in r['overrides'] if rid not in rejected]}
                 for r in rules if r['id'] not in rejected]
    notes = [f"Rule {rid} withheld after a counterexample at {ids[0]}." for rid, ids in sorted(withheld.items())]
    return {'rules': rules, 'unresolved': policy['unresolved'] + notes}, withheld


def reflection_evidence(context, policy, report, cards, model, summary, regressions, instruction, family, outcomes=()):
    lost = {rid for entry in regressions for rid in entry['lost_records']}
    failures = [r for r in report['records'] if r['verdict'] != 'support' or r['record_id'] in lost]
    failures.sort(key=lambda r: (r['record_id'] not in lost, r['verdict'] != 'conflict'))
    payload = dict(event_family=family, action=policy['rules'][0]['event'], candidate=policy,
                   l1_cards=cards, rule_counts=report['rule_counts'],
                   verification_counts=report['counts'], verification_by_event=summary, support_regressions=regressions,
                   failures=[], deferred_record_ids=[r['record_id'] for r in failures])
    if outcomes:
        payload['case_outcomes'] = outcomes
    for row in failures:
        detail = {k: row[k] for k in ('record_id', 'bucket_id', 'assessments', 'verdict')}
        trial = {**payload, 'failures': [*payload['failures'], {**detail, **historical_evidence(row)}],
                 'deferred_record_ids': [k for k in payload['deferred_record_ids'] if k != row['record_id']]}
        if model.counter(baseline.messages(context, instruction, trial)) + 4096 <= model.settings.context_window:
            payload = trial
    if failures and not payload['failures']:
        raise ValueError('A complete action-local reflection example exceeds the context window')
    return payload


class CountedFactory:
    """Count cache hits per invocation. RecordedModel logs provide durable API usage."""
    def __init__(self, factory, request_pool=None):
        self.factory = factory
        self.request_pool = request_pool
        self.cache_hits = Counter()
        self.lock = Lock()

    def __call__(self, folder):
        return self.factory(folder)

    def cache_hit(self, phase):
        with self.lock:
            self.cache_hits[phase] += 1

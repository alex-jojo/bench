"""The wire format and solver-facing text for one concrete action."""
from collections import defaultdict

from jsonschema import Draft7Validator

from ..python_replay import l2_refinement as baseline
from ..python_replay.l1_support import encode
from ..python_replay.l2_refinement import object_schema
from . import l2_prompts


PROPOSE = """Write one rule for the supplied concrete action, including its arguments.
Describe its effects in conditional branches inside that rule. Use only pre-action facts
in each condition. Give a testable prediction or a precise procedure in each effect.
Make conditions mutually exclusive. Merge cases that follow the same transformation.
For example, a bit flip can describe both 0 going to 1 and 1 going to 0. Cite the
supporting training buckets for each branch. Leave uncovered states in unresolved.
For a label submission, describe when that label would be accepted or rejected.
A rejected submission only excludes that label for that input."""

SELECTION_PROPOSAL = """Decide whether this option belongs in the completed order. It may be
always required, never required, or conditional on at most two of the five order attributes.
Use the simplest policy consistent with the training evidence. A constant policy has
condition "always". For a conditional policy, give mutually exclusive include and skip
conditions. Merge cases with the same decision.

Return one rule for the supplied action. In each branch, put the selection condition in
when and start effect with "Include" or "Skip", followed by the option and the observed
effect of executing the action. Cite the supporting buckets. Record undecidable cases in
unresolved. Check the rule against successful final sets, including absent options, and
against informative first-use rewards. An untried action in a failed case has no label."""

SELECTION_PROPOSALS = {
    ('GB', 'pack'): SELECTION_PROPOSAL + """
A valid first pack earns 1 for a required item and 0 for an unneeded item. Extra copies
and rejected calls also earn 0. Check the box before using a reward as evidence.""",
    ('OL', 'add_section'): SELECTION_PROPOSAL + """
A valid first addition earns 1 for a required section and 0 for an unneeded section.
Duplicates and rejected calls earn 0. A successful final draft lists exactly the
required section IDs. The environment fills in the employee details automatically.""",
    ('OL', 'write_section'): SELECTION_PROPOSAL + """
Every section has reference values. A valid first write with all fields copied correctly
earns 1 for a required section and 0 for an unneeded section. Check field values, prior
copies and rejection before interpreting a zero. Decide section membership separately
from whether the supplied arguments would earn credit.""",
}

OPTION_PROPOSALS = {
    ('PR', 'inspect'): SELECTION_PROPOSAL + """
Include means inspect this check for the current application and include its result
in the report. Use only the five application profile attributes to decide applicability.
On the first valid inspection of the check, reward 1 means applicable and 0 means
inapplicable. Rejected and repeated calls give no such evidence. The finding describes
the material. Both consistent and defective checks can be required. A successful
report lists exactly the required checks. Never reuse an application or evidence ID.""",
    ('MR', 'enable_device'): SELECTION_PROPOSAL + """
Use the five booking attributes to decide which devices should be on at ready.
Every device starts off. Include means enable this device. Skip means leave it off.
On the first valid enable, reward 1 means required and 0 means unnecessary.
Repeats and rejected calls give no new evidence. A successful final on-list
identifies the complete set of required devices.""",
    ('MR', 'set_device'): SELECTION_PROPOSAL + """
Decide this device's target state from the five booking attributes. Include means the
device should be ON at ready. Skip means it should be OFF, even if it started on.
The action names the device. Each bucket event records the requested on value.
Use evidence from both directions. Reward 1 identifies the first correction of
an initially wrong device, so a rewarded on=false request establishes an OFF target.
Zero alone cannot establish a target. A successful final on-list gives the exact
targets, including unchanged devices. The starting state only affects which calls
are needed. Keep it out of the target conditions.""",
}

NO_REPLAY_PROPOSALS = {**SELECTION_PROPOSALS, **OPTION_PROPOSALS}

REFLECT = """Revise the branches of the single action rule using the supplied training
triples and replay findings. Compare the selected branch's prediction to the observed
effect. For an uncovered state, add a branch only when supported. Keep supported cases,
resolve overlapping conditions and merge equivalent transformations. Check regressions
against earlier supported triples. Return the complete rule and its unresolved states."""

JUDGE = """The rule has mutually exclusive branches numbered from 1. Use only the
pre-action state and concrete action to select the applicable branch before comparing
its prediction with the observation. Return its number in branch only for applies=yes.
If no condition holds, return applies=no and branch=null. If the facts are insufficient
or multiple conditions hold, return applies=unknown and branch=null. In both cases
return effect=unknown. Branch order conveys no priority."""

PROTOCOL = 'concrete_action_branch_triple_v8'
OL_BINDING = ('In write_section, {"reference": "field"} means copy the value of that field '
              'from the current work order reference. All other field values are literal.')


def policy_schema(event, cards):
    text = {'type': 'string', 'minLength': 1}
    citations = {'type': 'array', 'minItems': 1, 'items': {'enum': [c['bucket_id'] for c in cards]}}
    branch = object_schema({'when': text, 'effect': text, 'supporting_buckets': citations})
    rule = object_schema({'id': {'const': 'R1'}, 'event': {'enum': [event]},
                          'branches': {'type': 'array', 'items': branch}})
    return object_schema({'rules': {'type': 'array', 'minItems': 1, 'maxItems': 1, 'items': rule},
                          'unresolved': {'type': 'array', 'items': text}})


class ExampleIdentifier(ValueError):
    def __init__(self, token, message=None):
        self.token = token
        super().__init__(message or f"Branch 'when' uses an example identifier ({token!r}).")


def prepare_branches(branches, *, check):
    """Report every offending condition against the original branch numbering."""
    invalid = {}
    for index, branch in enumerate(branches, 1):
        try:
            check(branch["when"].strip())
        except ExampleIdentifier as exc:
            invalid[f"branch_{index}"] = exc.token
    if invalid:
        raise baseline.RuleFieldError(
            "Example identifiers found in when (first match per branch): " + encode(invalid),
            {name: ["when"] for name in invalid})

    # Merge only exact matches. The action validator still rejects a shared
    # condition with conflicting effects. Retain the first appearance of each ID.
    merged = {}
    for branch in branches:
        key = branch["when"].strip(), branch["effect"].strip()
        if key not in merged:
            merged[key] = branch
        else:
            first = merged[key]
            citations = dict.fromkeys(first["supporting_buckets"] + branch["supporting_buckets"])
            merged[key] = dict(first, supporting_buckets=list(citations))
    return list(merged.values())


def repair_conditions(context, instruction, facts, policy, error):
    """Constrain retries to invalid predicates and reconstruct the entire rule locally."""
    rule, = policy["rules"]
    branches = {f"branch_{i}": b for i, b in enumerate(rule["branches"], 1)}
    field = object_schema({"when": {"type": "string", "minLength": 1}})
    wire = object_schema({name: field for name in error.fields})
    payload = dict(facts, branches=branches, validation_error=str(error), editable_fields=error.fields)
    prompt = l2_prompts.messages(context, instruction, payload)

    def assemble(edits):
        updated = [dict(branch, when=edits[name]["when"]) if name in error.fields else branch
                   for name, branch in branches.items()]
        return {**policy, "rules": [{**rule, "branches": updated}]}

    return prompt, wire, assemble


def validator(schema, *, check_condition=None, prepare_branches=None):
    check = Draft7Validator(schema)

    def validate(policy):
        error = next(check.iter_errors(policy), None)
        if error:
            raise ValueError(f'Invalid action rule at {list(error.path)}: {error.message}')
        if prepare_branches:
            rule, = policy['rules']
            branches = prepare_branches(rule['branches'])
            policy = {**policy, 'rules': [{**rule, 'branches': branches}]}
        conditions = set()
        for b in policy['rules'][0]['branches']:
            condition = b['when'].strip()
            if not condition or not b['effect'].strip() or condition in conditions:
                raise ValueError('Each branch needs a distinct nonempty condition and a testable effect')
            if check_condition:
                check_condition(condition)
            conditions.add(condition)
        return policy

    return validate


def operational_policy(selected, candidates):
    """Withhold contradicted predictions while retaining the action and its sound branches."""
    witnesses = defaultdict(set)
    earlier_conflicts = set()
    before_selection = True
    for candidate in candidates:
        branches = candidate['policy']['rules'][0]['branches']
        for row in candidate['report']['records']:
            finding, = row['assessments']
            if finding['verdict'] == 'conflict':
                b = branches[finding['branch'] - 1]
                witnesses[b['when'], b['effect']].add(row['record_id'])
                if before_selection:
                    earlier_conflicts.add(row['record_id'])
        if candidate is selected:
            before_selection = False

    policy = selected['policy']
    rule, = policy['rules']
    for row in selected['report']['records']:
        finding, = row['assessments']
        if row['record_id'] in earlier_conflicts and finding['branch'] is not None and finding['verdict'] == 'unknown':
            b = rule['branches'][finding['branch'] - 1]
            witnesses[b['when'], b['effect']].add(row['record_id'])
    kept, withheld = [], {}
    notes = list(policy['unresolved'])
    for number, branch in enumerate(rule['branches'], 1):
        conflicts = witnesses.get((branch['when'], branch['effect']))
        if conflicts:
            withheld[str(number)] = sorted(conflicts)
            kept.append({**branch, 'effect': 'Unknown.'})
            notes.append(f"Unresolved effect when {branch['when']} (training record {min(conflicts)}).")
        else:
            kept.append(branch)
    return {'rules': [{**rule, 'branches': kept}], 'unresolved': notes}, withheld


def render(policy, cards=()):
    rule, = policy['rules']
    lines = ['## Action ' + encode(rule['event']), '']
    event = rule['event']
    args = event.get('arguments') if isinstance(event, dict) and event.get('tool') == 'write_section' else None
    fields = args.get('fields') if isinstance(args, dict) else None
    if isinstance(fields, dict) and any(v == {'reference': k} for k, v in fields.items()):
        lines.extend([OL_BINDING, ''])
    citations = {}
    for card in cards:
        if scope := card.get('evidence_scope'):
            bid = card['bucket_id']
            citations[bid] = f"{bid} ({scope['group_count']} of {scope['source_card_count']} card records in this action)"
    for b in rule['branches']:
        evidence = ', '.join(citations.get(bid, bid) for bid in b['supporting_buckets'])
        lines.append(f"- When {b['when']}, {b['effect']} (evidence: {evidence})")
    lines.append('\nThe effect is unknown when no single branch applies.')
    if policy['unresolved']:
        lines.extend(['', '### Unresolved', '', *('- ' + note for note in policy['unresolved'])])
    return '\n'.join(lines) + '\n'

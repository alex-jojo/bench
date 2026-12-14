"""Keep training-example identities out of Dependency action-rule conditions."""
import re
from collections import Counter, defaultdict

from ..python_replay import dependency_evidence, l2_refinement as baseline
from ..python_replay.l1_support import encode


PROPOSE = """Write one operational rule for the supplied action and argument binding.
Use mutually exclusive branches with pre-call conditions in when and an
immediate status and concrete effect in effect. A bucket supplies evidence.
Put bucket IDs only in supporting_buckets. Combine all buckets supporting
the same condition and effect in one branch, even across different orders.
Do not put citations in when or effect, including parenthetical examples.
For example, if two orders both succeed with the same inputs, test the
inputs once and cite both buckets. Never use S1, O2 or a bucket number
to explain which order succeeds. Preserve real task values such as outputs.
Before returning the rule, remove any distinction based on an example ID
and recheck the branches. If effects differ, distinguish them only with
observed pre-call facts or record the uncertainty in unresolved.
Resolve conflicts in the L1 hypotheses using operation_receipts, one per
training call. Each state_id links to pre_action_states. before_outputs is
the confirmed inventory immediately before the call. Null means unknown.
Use added and removed for changes. An after_snapshot alone is not a delta.
inventory_counts lists the number of known inventories containing each item
by status. Exclude unknown inventories from absence claims. Product orders
are counted separately for each required_output.

For processing, compare all processing_completed calls with candidate_void
calls. Start with pairs whose inventories differ by one item. Name the
smallest supported set of candidate inputs that distinguishes the outcomes.
Check every proposed requirement against completions without that item.
Distinguish a possible direct prerequisite from ancestors or incidental
stock. Keep tied explanations in unresolved. Preserve exact output names
and distinguish newly produced items from starting stock and required_output.
Check resources, repeated calls and work order binding before attributing
failure to a missing input. Keep routine costs brief.

For a product submission, compare publication_accepted and publication_rejected
within each requested target and tool. Distinguish a public local handoff
from hidden product acceptance. Processing can succeed in a rejected order.
Never use later receipts, rewards or scores as pre-call facts. A single
outcome does not establish a converse. Leave unsupported branches unresolved.
Return one JSON policy with rules and unresolved."""


def operation_receipts(records):
    """Align the immediate status with the state IDs in proposal_evidence."""
    states = {}
    calls = []
    for record in records:
        source = record["source"]
        state = states.setdefault(encode(record["condition"]), f"S{len(states) + 1}")
        initial = record["condition"].get("opening", {}).get("initial", {})
        calls.append(dict(bucket_id=record["bucket_id"], state_id=state,
                          required_output=initial.get("required_output"),
                          before_outputs=dependency_evidence.inventory(source),
                          **dependency_evidence.receipt(source)))
    return calls


def inventory_counts(calls):
    """Count pre-call membership by observed result without assigning causality."""
    rows = defaultdict(lambda: dict(calls=0, unknown=0, present=Counter()))
    for call in calls:
        status = call["operation_status"]
        target = call["required_output"] if status.startswith("publication_") else None
        row = rows[status, target]
        row["calls"] += 1
        if call["before_outputs"] is None:
            row["unknown"] += 1
        else:
            row["present"].update(sorted(set(call["before_outputs"])))
    return [dict(operation_status=status, **({"required_output": target} if target is not None else {}), **counts)
            for (status, target), counts in rows.items()]


INSTRUCTION = """
Use pre-action task facts such as required_output, available_outputs, prerequisites
and remaining resources in each when. Keep case, sample, record, bucket, state
and opening identifiers in evidence only. Never select a branch by a particular
work order, a list of orders, or any part of an order identifier. For a genuine
call-target check, write arguments.work_order_id == opening.initial.work_order_id
or its != form. Other task identifiers may express a real component, output or
prerequisite. Use the current order binding for action arguments copied from the
opening. Leave distinctions without a task-fact basis unresolved."""

_METADATA = re.compile(
    r'\b(?:work[ _-]?order[ _-]?(?:ids?|number)|'
    r'(?:case|sample|training|trajectory|record|bucket|state|opening|instance|task)[ _-]?(?:ids?|number|index)|'
    r'training[-_]R?\d+|R\d{2,}|source[./]case)\b|'
    r'\b(?:case|sample|trajectory|record|bucket|work[ _-]order)\b'
    r'(?=\s*(?:[=!<>]|\b(?:in|is|matches|begins|starts|ends|prefix|suffix)\b))', re.I)
_ORDER_RELATION = re.compile(
    r'(?<![\w.])(?:arguments\.)?work_order_id\s*(?:==|!=|matches|does not match)\s*'
    r'opening\.initial\.work_order_id(?=\s*(?:$|[)]|\band\b|\bor\b|&&|\|\|))', re.I)

# A training case and a real component can share a spelling. Accept that value
# in a direct test of the task field only if the records independently ground it.
_TASK_VALUE = re.compile(
    r"""\b(?P<field>[a-zA-Z_]\w*)\s*(?:==|!=|\bcontains\b)\s*(?P<q>['"])(?P<value>[^'"]+)(?P=q)"""
    r"""|(?P<q2>['"])(?P<member>[^'"]+)(?P=q2)\s+(?:not\s+)?in\s+(?:[\w.]+\.)?(?P<collection>\w+)\b""")


class ExampleIdentifier(ValueError):
    def __init__(self, token):
        self.token = token
        super().__init__(f"Dependency branch 'when' uses an example identifier ({token!r}). "
                         "Use pre-action task facts, or leave the distinction unresolved." + INSTRUCTION)


def condition_check(records, evidence):
    identities = set(evidence.get('openings', ())) | set(evidence.get('pre_action_states', ()))
    identities.update(evidence.get('concrete_events', ()))
    identities.update(row['case'] for row in evidence.get('case_outcomes', ()))
    task_values = set()

    def collect(facts):
        for key, value in facts.items():
            field = key.rsplit('.', 1)[-1]
            if _METADATA.search(field) or field in {'id', 'case', 'sample', 'record', 'trajectory'}:
                if isinstance(value, str):
                    identities.add(value)
            elif isinstance(value, dict):
                collect(value)
            elif isinstance(value, str):
                task_values.add((field, value))
            elif isinstance(value, list):
                task_values.update((field, item) for item in value if isinstance(item, str))

    for row in records:
        identities.update((row['record_id'], row['bucket_id'], row['source']['case']))
        collect(row['condition'])
    literals = '|'.join(re.escape(s) for s in sorted(identities, key=len, reverse=True) if s)
    identifier = re.compile(r'(?<!\w)(?:' + literals + r')(?!\w)', re.I) if literals else None

    def checked_task_value(match):
        field = match['field'] or match['collection']
        value = match['value'] or match['member']
        if (field, value) in task_values:
            return field
        return match[0]

    def check(condition):
        remaining = _ORDER_RELATION.sub(' ', condition)
        remaining = _TASK_VALUE.sub(checked_task_value, remaining)
        hit = _METADATA.search(remaining) or (identifier and identifier.search(remaining))
        if hit:
            raise ExampleIdentifier(hit.group())

    return check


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


REPAIR = """Return only the replacement when fields listed in editable_fields.
Use the named branch keys. The action, effects, citations and all other
branches are fixed. Match operation_receipts to pre_action_states by
state_id and use opening_id to look up overrides to shared_opening.
Compare the pre-call facts behind the cited receipts.
Remove example identifiers even from notes in a condition. Replace a
literal order check with a current-order comparison only if binding matters.
Do not invent a distinction to keep two branches separate. Use identical
wording for identical conditions with the same effect.""" + INSTRUCTION


def repair_conditions(context, evidence, policy, error):
    """Constrain retries to invalid predicates and reconstruct the entire rule locally."""
    rule, = policy["rules"]
    branches = {f"branch_{i}": b for i, b in enumerate(rule["branches"], 1)}
    field = baseline.object_schema({"when": {"type": "string", "minLength": 1}})
    wire = baseline.object_schema({name: field for name in error.fields})
    facts = {key: evidence[key] for key in ("action", "operation_receipts", "pre_action_states",
                                            "shared_opening", "openings") if key in evidence}
    payload = dict(facts, branches=branches, validation_error=str(error), editable_fields=error.fields)
    prompt = baseline.messages(context, REPAIR, payload, compact=True)

    def assemble(edits):
        updated = [dict(branch, when=edits[name]["when"]) if name in error.fields else branch
                   for name, branch in branches.items()]
        return {**policy, "rules": [{**rule, "branches": updated}]}

    return prompt, wire, assemble

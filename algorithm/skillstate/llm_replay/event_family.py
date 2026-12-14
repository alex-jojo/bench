"""Partition a prepared instance by action scope and build its proposal evidence."""
import hashlib
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field

from ..python_replay import l2_refinement as baseline
from ..python_replay.task_effects import bind_ol_fields


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def event_family(event):
    """Use an explicit operation identifier. Ambiguous wrappers stay exact."""
    def named(obj, key):
        return isinstance(obj.get(key), str) and obj[key].strip() and obj[key] != "*"

    if isinstance(event, dict):
        for key in ("tool", "name"):
            if named(event, key):
                return f"{key}:{event[key]}"
        if set(event) == {"submitted"}:
            return "submitted:*"
        for key in ("action", "op"):
            if named(event, key):
                return f"{key}:{event[key]}"
            inner = event.get(key)
            if isinstance(inner, dict):
                for selector in ("tool", "name"):
                    if named(inner, selector):
                        return f"{key}.{selector}:{inner[selector]}"
                break
    return "exact:" + canonical(event)


@dataclass
class Group:
    key: str
    cards: list = field(default_factory=list)
    records: list = field(default_factory=list)

    @property
    def directory(self):
        prefix = re.sub(r"[^a-z0-9]+", "-", self.key.lower()).strip("-")[:48] or "event"
        return f"{prefix}-{digest(self.key)[:12]}"


def partition(cards, records):
    groups, owners, seen = {}, {}, set()
    for card in cards:
        bid = card["bucket_id"]
        if bid in owners:
            raise ValueError(f"Duplicate L1 card {bid}")
        key = event_family(card["event"])
        group = groups.setdefault(key, Group(key))
        group.cards.append(card)
        owners[bid] = group
    counts = Counter()
    for row in records:
        rid, bid = row["record_id"], row["bucket_id"]
        if rid in seen or bid not in owners:
            raise ValueError(f"Duplicate or unassigned record {rid}")
        seen.add(rid)
        group = owners[bid]
        if event_family(baseline.replay_event(row)) != group.key:
            raise ValueError(f"Record {rid} disagrees with the event family of {bid}")
        group.records.append(row)
        counts[bid] += 1
    if not cards or any(not counts[c['bucket_id']] or counts[c['bucket_id']] != c['n'] for c in cards):
        raise ValueError("Record multiplicities differ from the L1 cards")
    return [groups[k] for k in sorted(groups)]


def group_evidence(group):
    """Retain concrete parameters even when a semantic bucket normalizes the action."""
    evidence = baseline.proposal_evidence(group.cards, group.records)
    # proposal_evidence numbers distinct conditions by first occurrence.
    state_ids = {}
    event_ids, events = {}, {}
    concrete = defaultdict(Counter)
    for row in group.records:
        state = state_ids.setdefault(baseline.encode(row['condition']), f'S{len(state_ids) + 1}')
        event = row['source']['event']
        if event != baseline.replay_event(row):
            eid = event_ids.setdefault(canonical(event), f'E{len(events) + 1}')
            events[eid] = event
            concrete[row['bucket_id']][state, eid] += 1
    for bucket, card in zip(evidence['buckets'], group.cards, strict=True):
        if 'evidence_scope' in card:
            bucket['evidence_scope'] = card['evidence_scope']
        members = concrete[bucket['bucket_id']]
        if members:
            bucket['concrete_event_counts'] = [[s, e, n] for (s, e), n in members.items()]
    return {**evidence, 'event_family': group.key, 'concrete_events': events}


def rule_action(record, *, selection=False):
    """Bind arguments copied from the current work order using only pre-action facts."""
    source = record['source']
    event = source['event']
    args = event.get('arguments') if isinstance(event, dict) else None
    if not isinstance(args, dict):
        return event
    # L1 retains the complete action. A compact L2 policy answers one question
    # per check or device. The bucket events still carry both switch directions.
    if selection and source.get('family') == 'multi_select':
        prefix = source['instance'][:-2]
        if prefix == 'PR' and event.get('tool') == 'inspect':
            application = record['condition']['opening']['initial']['application']
            if (set(args) != {'application_id', 'check_id'} or
                    args['application_id'] != application['application_id']):
                raise ValueError("Expected an inspection of the current application")
            return {'tool': 'inspect', 'arguments': {'check_id': args['check_id']}}
        if prefix == 'MR' and event.get('tool') == 'set_device':
            if set(args) != {'device', 'on'} or type(args['on']) is not bool:
                raise ValueError("Expected a device and a Boolean switch setting")
            return {'tool': 'set_device', 'arguments': {'device': args['device']}}
    if (source.get('family') in (None, 'multi_select') and source.get('instance', '')[:-2] == 'OL'
            and event.get('tool') == 'write_section' and isinstance(args.get('fields'), dict)):
        condition = record['condition']
        opening = condition.get('opening', condition)
        reference = opening.get('work_order', opening).get('reference', {})
        fields = bind_ol_fields(args['fields'], reference)
        return {**event, 'arguments': {**args, 'fields': fields}}
    if source.get('family') != 'dependency':
        return event
    order = record['condition'].get('opening', {}).get('initial', {}).get('work_order_id')
    if isinstance(order, str) and order and args.get('work_order_id') == order:
        return {**event, 'arguments': {**args, 'work_order_id': {'from': 'opening.initial.work_order_id'}}}
    return event


def partition_actions(cards, records, *, selection=False):
    """Split L1 buckets by the action and its task-relevant argument bindings."""
    cards_by_id = {c['bucket_id']: c for c in cards}
    groups = {}
    for family in partition(cards, records):
        for row in family.records:
            key = 'exact:' + canonical(rule_action(row, selection=selection))
            groups.setdefault(key, Group(key)).records.append(row)
    for group in groups.values():
        members = defaultdict(list)
        for row in group.records:
            members[row['bucket_id']].append(row['record_id'])
        for bid, record_ids in members.items():
            card = cards_by_id[bid]
            if len(record_ids) != card['n']:
                scope = {'source_card_count': card['n'], 'group_count': len(record_ids),
                         'group_record_ids': record_ids}
                card = {**card, 'n': len(record_ids), 'evidence_scope': scope}
            group.cards.append(card)
    return [groups[k] for k in sorted(groups)]

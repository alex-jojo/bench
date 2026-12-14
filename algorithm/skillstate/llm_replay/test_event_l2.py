"""Exercise family boundaries, complete model provenance and replay without a GPU."""
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from threading import Barrier, Lock
from types import SimpleNamespace
from unittest.mock import patch

from ..python_replay.bucket_skills import build_tasks
from ..python_replay.effect_buckets import group as make_buckets
from ..python_replay.public_steps import extract_steps
from .event_family import Group, canonical, event_family, group_evidence, partition, partition_actions
from . import group_refinement as grouped
from . import action_rules
from . import dependency_conditions
from .group_refinement import pair_regressions
from .l2_refinement import refine_group
from .prepare_event_suite import training_plan
from ..python_replay import l2_refinement as baseline
from .synthesize_event_l2 import read, run_instance, usage, CountedFactory
from .test_replay import Model, answer, finding, review, rule


def action_rule(payload, condition='Always'):
    card = payload.get('buckets', payload.get('l1_cards'))[0]
    branch = {'when': condition, 'effect': 'The recorded action succeeds.', 'supporting_buckets': [card['bucket_id']]}
    return {'id': 'R1', 'event': payload['action'], 'branches': [branch]}


class FamilyTests(unittest.TestCase):
    def test_full_suite_plan_counts_concrete_actions_and_closing_only_cases(self):
        ids = [f'H{i:02d}' for i in range(1, 21)]
        steps = []
        for i, case in enumerate(ids):
            actions = [] if i == 0 else [{'tool': 'pack', 'arguments': {'item': 'ab'[i % 2]}}]
            actions.append({'tool': 'seal'})
            history = {f'step/{n}': {'action': action, 'reward': 1} for n, action in enumerate(actions, 1)}
            steps.extend(extract_steps('multi_select', 'GB01', case, {**history, 'task_success': True}))
        data = make_buckets(steps)
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / 'skills.json'
            planned = training_plan(data, 'GB01', set(ids), archive)
            self.assertEqual((planned['training_cases'], planned['records'], planned['groups']), (20, 19, 2))
            self.assertFalse(planned['reuse_l1'])
            cards = [dict(bucket=t, skill='Public packing evidence') for t in build_tasks(data, 'GB01')]
            archive.write_text(json.dumps(cards))
            self.assertTrue(training_plan(data, 'GB01', set(ids), archive)['reuse_l1'])
            with self.assertRaisesRegex(ValueError, 'training cases'):
                training_plan(data, 'GB01', set(ids[1:]), archive)

    def test_click_e_branches_replay_and_reflect_at_most_three_times(self):
        event = {'name': 'click', 'button': 'E'}
        transitions = [('000111001', '000100001'), ('010110101', '010101101'),
                       ('011100011', '011110011')]
        cards, rows = [], []
        for i, (before, after) in enumerate(transitions):
            bid = f'B{i}'
            effect = {'state': {'kind': 'state_diff', 'compared': True}}
            cards.append(dict(bucket_id=bid, n=1, event=event, effect=effect, skill='Observed board change.'))
            rows.append(dict(record_id=bid, bucket_id=bid, condition={'colors': before}, effect=effect,
                             source={'case': bid, 'event': event, 'after_state': {'colors': after}}))
        group, = partition_actions(cards, rows)
        schema = action_rules.policy_schema(event, cards)
        validate = action_rules.validator(schema)
        observed_rounds = []

        def reply(payload, meta):
            if meta['phase'] == 'verification':
                triple = payload['record']
                self.assertEqual(triple['event'], event)
                self.assertEqual(set(payload), {'rule', 'record'})
                before = triple['condition']['colors']
                after = triple['observed']['after_state']['colors']
                branches = payload['rule']['branches']
                number = 1 if before[4] == '1' else 2
                if number > len(branches):
                    return {**finding(payload, 'unknown', 'no'), 'branch': None}
                flips = (4, 5) if branches[number-1]['effect'] == 'Flip E and F.' else (4,)
                predicted = ''.join(str(1-int(bit)) if i in flips else bit for i, bit in enumerate(before))
                return {**finding(payload, 'support' if predicted == after else 'conflict'), 'branch': number,
                        'applies_evidence': ['/condition/colors'], 'effect_evidence': ['/observed/after_state/colors']}
            observed_rounds.append(meta['round'])
            if meta['phase'] == 'reflection':
                self.assertTrue(payload['failures'])
                self.assertEqual(payload['candidate']['rules'][0]['event'], event)
                self.assertNotIn('trajectories', payload)
            branches = [{'when': 'E is 1', 'effect': 'Flip E and F.' if meta['round'] >= 3 else 'Flip E.',
                         'supporting_buckets': ['B0', 'B1']}]
            if meta['round'] >= 1:
                branches.append({'when': 'E is 0', 'effect': 'Flip E.', 'supporting_buckets': ['B2']})
            candidate = {'rules': [{'id': 'R1', 'event': event, 'branches': branches}], 'unresolved': []}
            for invalid in ([*candidate['rules'], *candidate['rules']], [{**candidate['rules'][0], 'overrides': []}],
                            [{**candidate['rules'][0], 'event': {**event, 'button': 'F'}}]):
                with self.assertRaises(ValueError):
                    validate({**candidate, 'rules': invalid})
            return candidate

        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            args = (SimpleNamespace(pyramid_context='Read the board in ABCDEFGHI order.'), 'P01', cards,
                    group_evidence(group), rows, None, folder)
            result = refine_group(*args, lambda _: Model(reply), 1, 3, family=group.key)
            self.assertEqual(observed_rounds, [0, 1, 2, 3])
            self.assertEqual(read(folder/'round-0/verification.json')['counts'], {'support': 0, 'conflict': 2, 'unknown': 1})
            self.assertEqual(result['report']['counts'], {'support': 3, 'conflict': 0, 'unknown': 0})
            self.assertEqual([r['assessments'][0]['branch'] for r in result['report']['records']], [1, 1, 2])
            self.assertEqual(read(folder/'operational-policy.json'), result['policy'])
            self.assertNotIn('overrid', (folder/'SKILL.md').read_text().lower())
            with self.assertRaisesRegex(ValueError, 'three reflection'):
                refine_group(*args, self.fail, 1, 4, family=group.key)

    def test_pack_priority_requires_a_shared_concrete_call(self):
        pack_d = {'tool': 'pack', 'arguments': {'item': 'd'}}
        pack_e = {'tool': 'pack', 'arguments': {'item': 'e'}}
        first = {**rule('R002'), 'event': pack_d, 'overrides': ['R003']}
        second = {**rule('R003'), 'event': pack_e, 'supporting_buckets': ['GB01-002']}
        cards = [{'bucket_id': r['supporting_buckets'][0], 'event': r['event'], 'effect': r['result']['fixed']}
                 for r in (first, second)]
        validate = grouped.candidate_validator('tool:pack', cards, baseline.scoped_policy_schema(cards))
        policy = {'rules': [first, second], 'unresolved': []}
        self.assertEqual(validate(policy)['rules'], [{**first, 'overrides': []}, second])
        self.assertEqual(first['overrides'], ['R003'])

        general = {**rule('general'), 'event': {'tool': 'pack', 'arguments': '*'}}
        policy = {**policy, 'rules': [first, second, general]}
        with self.assertRaises(baseline.RuleFieldError) as rejected:
            validate(policy)
        _, wire, apply = grouped.repair_fields('', cards, policy, rejected.exception)
        field = wire['properties']['R002']['properties']['overrides']
        self.assertEqual(field['items']['enum'], ['general'])
        fixed = apply({'R002': {'overrides': ['general']}})
        self.assertEqual(validate(fixed), fixed)

    def test_priority_retry_preserves_other_edits_in_rejected_draft(self):
        # OL01: a cycle in 001/002 must never roll 005 back to its previous prediction.
        cards = [{'bucket_id': 'GB01-001', 'event': {'tool': 'submit'}, 'effect': rule('r')['result']['fixed']}]
        ids = ['001', '002', '005', 'protected']
        policy = {'rules': [rule(rid, 'submit') for rid in ids], 'unresolved': ['Earlier uncertainty.']}
        schema = baseline.scoped_policy_schema(cards)
        detail = {'record_id': 'R08/step/4', 'bucket_id': 'GB01-001', 'verdict': 'conflict',
                  'assessments': [{'rule_id': rid, 'verdict': 'conflict' if rid != 'protected' else 'support',
                                   'applies': 'yes', 'overridden_by': []} for rid in ids]}
        payload = {'candidate': policy, 'failures': [detail], 'support_regressions': []}
        payload.update(grouped.edit_targets(payload))
        edit = grouped.reflection_edit(payload, schema)
        self.assertEqual(set(edit[0]['properties']), {'001', '002', '005'})
        updated = {**rule('005', 'submit'), 'when': 'Remote employee only.'}
        calls = []

        def reply(data, _):
            calls.append(data)
            if len(calls) == 1:
                return {'001': {**rule('001', 'submit'), 'overrides': ['002']},
                        '002': {**rule('002', 'submit'), 'overrides': ['001']}, '005': updated}
            self.assertEqual(data['editable_fields'], {'001': ['overrides'], '002': ['overrides']})
            patch = {'001': {'overrides': ['002']}, '002': {'overrides': []}}
            if len(calls) == 2:
                patch['005'] = {'when': 'Always'}
            return patch

        def repair(draft, error):
            return grouped.repair_fields('Public task', cards, draft, error)

        with tempfile.TemporaryDirectory() as temp:
            args = (Path(temp), baseline.messages('Public task', 'Repair', payload), schema,
                    grouped.candidate_validator('tool:submit', cards, schema), {'phase': 'reflection'})
            result = baseline.request(lambda _: Model(reply), *args, candidate_cards=cards,
                                      candidate_edit=edit, field_repair=repair)
            self.assertEqual(len(calls), 3)
            self.assertEqual(result['rules'][2:], [updated, policy['rules'][3]])
            self.assertEqual(result['rules'][1]['overrides'], [])
            self.assertEqual(result, baseline.request(self.fail, *args, candidate_cards=cards,
                                                      candidate_edit=edit, field_repair=repair))

    def test_export_rechecks_counterexamples_after_withholding_an_override(self):
        rules = [{**rule('upper'), 'overrides': ['lower']}, rule('lower'), rule('safe')]
        for r in rules:
            r['when'] = r['id']
        def candidate(rows):
            records = [dict(record_id=key, assessments=[
                dict(rule_id=r['id'], applies='no' if v == 'outside' else 'yes',
                     verdict='unknown' if v == 'outside' else v) for r, v in zip(rules, verdicts)
            ]) for key, verdicts in rows]
            return {'policy': {'rules': rules, 'unresolved': []}, 'report': {'records': records}}
        previous = candidate([('R08', ['conflict', 'outside', 'support']),
                              ('R11', ['support', 'conflict', 'support'])])
        selected = candidate([('R08', ['unknown', 'outside', 'support']),
                              ('R11', ['support', 'conflict', 'support'])])
        exported, withheld = grouped.operational_policy(selected, [previous, selected])
        self.assertEqual(withheld, {'upper': ['R08'], 'lower': ['R11']})
        self.assertEqual(exported['rules'], [rules[-1]])
        self.assertEqual(selected['policy']['rules'], rules)

    def test_completion_evidence_through_fresh_and_archived_l1(self):
        for instance, action, closing in [('GB01', 'pack', 'seal'), ('PR01', 'inspect', 'submit_report'),
                                          ('MR01', 'set_device', 'ready'), ('OL01', 'write_section', 'submit')]:
            steps = list(extract_steps('multi_select', instance, 'A', {
                'step/1': {'action': {'tool': action}, 'reward': 1},
                'step/2': {'action': {'tool': closing}, 'reward': 0}, 'task_success': True}))
            steps += list(extract_steps('multi_select', instance, 'B', {
                'step/1': {'action': {'tool': closing}, 'reward': 0}, 'task_success': False}))
            # Reproduce a pre-change public bucket file and its original L1 card IDs.
            with patch.dict('algorithm.skillstate.python_replay.effect_buckets.COMPLETION_TOOLS', clear=True):
                archived = make_buckets(steps)
                old_cards = [{'bucket': b, 'skill': 'Archived ' + b['id']} for b in build_tasks(archived, instance)]
            for reuse in (False, True):
                with self.subTest(instance=instance, reuse=reuse), tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    args = SimpleNamespace(buckets=root / 'inputs.json', output=root / 'out', workers=1, gpu=0,
                                           l1_root=root / 'archive' if reuse else None, max_reflections=1)
                    args.buckets.write_text(json.dumps(archived if reuse else make_buckets(steps)))
                    if reuse:
                        (args.l1_root / instance).mkdir(parents=True)
                        (args.l1_root / instance / 'skills.json').write_text(json.dumps(old_cards))
                    inputs = SimpleNamespace(family='multi_select', pyramid_context='Public task instructions',
                                             training=lambda _: ['A', 'B'], training_id=str)
                    phases = Counter()

                    def reply(payload, meta):
                        phase = meta['phase']
                        phases[phase] += 1
                        if phase == 'bucket_skill':
                            self.assertEqual(payload['event']['tool'], action)
                            self.assertEqual([r['case'] for r in payload['case_outcomes']], ['A'])
                            return {'skill': 'Observed the selected action.'}
                        if phase == 'l1_review':
                            self.assertEqual(list(payload['records']), ['A/step/1'])
                            self.assertEqual([r['case'] for r in payload['case_outcomes']], ['A'])
                            return review(payload)
                        if phase == 'verification':
                            self.assertNotIn('case_outcomes', payload)
                            self.assertEqual(payload['record']['event']['tool'], action)
                            self.assertNotIn('terminal.task_success', json.dumps(payload['record']))
                            return {**finding(payload, 'conflict'), 'branch': 1}
                        self.assertEqual(payload['action'], {'tool': action})
                        self.assertEqual([(r['case'], r['feedback']['terminal.task_success'])
                                          for r in payload['case_outcomes']], [('A', True), ('B', False)])
                        return {'rules': [action_rule(payload)], 'unresolved': []}

                    with patch.object(baseline, 'request', wraps=baseline.request) as requests:
                        run_instance(inputs, instance, args, lambda _: Model(reply))
                    prompts = {call.args[5]['phase']: call.args[2][-1]['content']
                               for call in requests.call_args_list}
                    if instance in ('GB01', 'OL01'):
                        self.assertTrue(prompts['propose'].startswith('Decide whether this option belongs'))
                        evidence = 'valid first pack' if instance == 'GB01' else 'valid first write'
                        self.assertIn(evidence, prompts['propose'])
                    else:
                        self.assertTrue(prompts['propose'].startswith(action_rules.PROPOSE))
                    self.assertTrue(prompts['reflection'].startswith(action_rules.REFLECT))
                    manifest = read(args.output / 'L2' / 'multi_select' / instance / 'manifest.json')
                    group, = manifest['groups']
                    self.assertEqual((group['event_family'], group['record_ids']),
                                     ('exact:' + canonical({'tool': action}), ['A/step/1']))
                    self.assertEqual(phases['bucket_skill'], int(not reuse))
                    self.assertEqual(phases['l1_review'], 1)
                    self.assertEqual(manifest['l1_verification']['passed'], 1)
                    self.assertEqual((phases['propose'], phases['reflection']), (1, 1))
                    inputs.training = lambda _: ['A']
                    with self.assertRaisesRegex(ValueError, 'only training cases'):
                        run_instance(inputs, instance, args, lambda _: Model(self.fail))

    def test_keys_and_paths(self):
        for key in ('tool', 'name', 'action', 'op'):
            self.assertEqual(event_family({key: 'pack', 'arg': 1}), f'{key}:pack')
            self.assertEqual(event_family({key: 'pack', 'arg': 2}), f'{key}:pack')
        self.assertEqual(event_family({'submitted': 'B'}), 'submitted:*')
        self.assertEqual(event_family({'action': {'tool': 'press', 'arg': 1}}), 'action.tool:press')
        self.assertNotEqual(event_family({'name': 'pack'}), event_family({'tool': 'pack'}))
        a, b = {'v': 2, 'w': 1}, {'w': 1, 'v': 2}
        self.assertEqual(event_family(a), event_family(b))
        self.assertTrue(event_family({'op': {'arg': 1}}).startswith('exact:'))
        self.assertNotEqual(event_family(a), event_family({'w': 0, 'v': 2}))
        self.assertRegex(Group('tool:../A:B').directory, r'^[a-z0-9-]+$')

    def test_dependency_protocol_actions_are_scoped_by_family_and_work_order(self):
        for iid, names, kept in [
            ('R01', ['inspect', 'aggregate', 'map_lines', 'publish'], ['map_lines']),
            ('CU01', ['inspect', 'install_runtime', 'submit_installation'], ['install_runtime']),
            ('FP01', ['inspect', 'cut_openings', 'publish'], ['cut_openings']),
            ('W01', ['inspect', 'deliver', 'finish_work_order'], ['deliver', 'finish_work_order']),
        ]:
            with self.subTest(instance=iid):
                events = {f'step/{i}': {'action': {'name': name}, 'observation': {'work_order_ended': False}}
                          for i, name in enumerate(names, 1)}
                steps = list(extract_steps('dependency', iid, 'case', events))
                section = make_buckets(steps)['instances'][iid]
                self.assertCountEqual([r['event']['name'] for r in section['protocol_steps']], set(names) - set(kept))
                self.assertCountEqual([leaf['event']['name'] for b in section['buckets'] for leaf in b['event_buckets']], kept)
        rail = list(extract_steps('state_prediction', 'R01', 'rail', {
            'step/1': {'before': ['AB'], 'action': {'key': 'K1'}, 'after': ['BC']}}))
        self.assertNotIn('protocol_steps', make_buckets(rail)['instances']['R01'])

    def test_work_order_binding_preserves_arguments_and_replays_original_calls(self):
        bound_id = {'from': 'opening.initial.work_order_id'}
        cases = [('first', 'first', 'left'), ('second', 'second', 'left'),
                 ('third', 'first', 'left'), ('fourth', 'fourth', 'right'), ('missing', None, 'left')]
        steps = []
        for case, target, slot in cases:
            args = {'slot': slot}
            if target is not None:
                args['work_order_id'] = target
            steps.extend(extract_steps('dependency', 'W01', case, {
                'initial': {'work_order_id': case},
                'step/1': {'action': {'name': 'shape_joint', 'arguments': args},
                           'observation': {'observation': {'available_outputs': ['output:shape_joint']}}}}))
        data = make_buckets(steps)
        cards, _, records = baseline.prepare(
            [{'bucket': b, 'skill': 'Observed shaping.'} for b in build_tasks(data, 'W01')], data, 'W01')
        groups = partition_actions(cards, records)
        self.assertEqual(sorted(len(g.records) for g in groups), [1, 1, 1, 2])
        shared, = [g for g in groups if len(g.records) == 2]
        event = {'name': 'shape_joint', 'arguments': {'slot': 'left', 'work_order_id': bound_id}}
        self.assertEqual(shared.key, 'exact:' + canonical(event))
        judged = []

        def reply(payload, meta):
            if meta['phase'] == 'verification':
                actual = payload['record']['event']
                self.assertEqual(payload['rule']['event'], actual)
                judged.append(actual['arguments']['work_order_id'])
                return {**finding(payload, 'support'), 'branch': 1}
            self.assertEqual(payload['action'], event)
            return {'rules': [action_rule(payload)], 'unresolved': []}

        with tempfile.TemporaryDirectory() as tmp:
            result = refine_group(SimpleNamespace(pyramid_context='Public workshop instructions'), 'W01',
                                  shared.cards, group_evidence(shared), shared.records, data['schema'], Path(tmp),
                                  lambda _: Model(reply), 1, 0, family=shared.key)
            self.assertEqual(result['policy']['rules'][0]['event'], event)
            self.assertCountEqual(judged, ['first', 'second'])

    def test_dependency_conditions_check_identity_only_in_when(self):
        row = {'record_id': 'R03/step/1', 'bucket_id': 'FP01-022', 'source': {'case': 'R03'},
               'condition': {'opening': {'initial': {'work_order_id': 'order-alpine',
                                                     'component_id': 'R03', 'prerequisites': ['R03']}}}}
        evidence = {'openings': {'O1': {}}, 'pre_action_states': {'S1': {}},
                    'case_outcomes': [{'case': 'case-larch'}]}
        check = dependency_conditions.condition_check([row], evidence)
        for when in ["work_order_id in ['order-alpine']", "the order is order-alpine",
                     "case == 'unseen'", "source.case ends with '3'", "state is S1 or O1",
                     "case-larch applies", "branch for R03/step/1", "FP01-022 applies",
                     "required_output == 'R03'", "work_order_id.endswith('03')", "work order ends in 03",
                     "arguments.work_order_id == opening.initial.work_order_id and case_id == 'R03'"]:
            with self.subTest(when=when), self.assertRaisesRegex(ValueError, 'example identifier'):
                check(when)
        for when in ["required_output == 'floor_slabs' and 'west_metric' in available_outputs",
                     "opening.initial.component_id == 'R03' and 'R03' in prerequisites",
                     "arguments.work_order_id != opening.initial.work_order_id"]:
            check(when)

    def test_dependency_retries_id_conditions_on_proposal_and_reflection_with_unbound_action(self):
        event = {'name': 'extract_wall_axes'}
        steps = list(extract_steps('dependency', 'FP01', 'R03', {
            'initial': {'work_order_id': 'floor-plan-FP01-training-R03', 'required_output': 'wall_axes'},
            'step/1': {'action': event, 'observation': {'observation': {'available_outputs': ['wall_axes']}}}}))
        data = make_buckets(steps)
        cards, _, records = baseline.prepare(
            [dict(bucket=b, skill='Produces wall axes.') for b in build_tasks(data, 'FP01')], data, 'FP01')
        group, = partition_actions(cards, records)
        attempts = Counter()
        good = "required_output == 'wall_axes'"

        def reply(payload, meta):
            phase = meta['phase']
            if phase == 'verification':
                self.assertEqual(payload['rule']['branches'][0]['when'], good)
                return {**finding(payload, 'unknown', 'no'), 'branch': None}
            attempts[phase] += 1
            invalid = "work_order_id == 'floor-plan-FP01-training-R03'" if phase == 'propose' else "case == 'R03'"
            when = invalid if attempts[phase] == 1 else good
            return {'rules': [action_rule(payload, when)], 'unresolved': []}

        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            refine_group(SimpleNamespace(pyramid_context='Public floor-plan task.'), 'FP01',
                         cards, group_evidence(group), records, data['schema'], folder,
                         lambda _: Model(reply), 1, 1, family=group.key)
            self.assertEqual(attempts, {'propose': 2, 'reflection': 2})
            self.assertEqual(read(folder / 'operational-policy.json')['rules'][0]['branches'][0]['when'], good)

    def test_ol_field_binding_preserves_raw_replay_and_literal_errors(self):
        steps = []
        for case, reference, written, section in [
                ('first', 'Ann', 'Ann', 'b'), ('second', 'Ben', 'Ben', 'b'),
                ('wrong', 'Ben', 'Ann', 'b'), ('missing', None, 'Ann', 'b'),
                ('other-section', 'Ann', 'Ann', 'c')]:
            fields = {} if reference is None else {'contact': reference}
            event = {'tool': 'write_section', 'arguments': {'section': section,
                                                            'fields': {'contact': written, 'note': 'fixed'}}}
            steps.extend(extract_steps('multi_select', 'OL01', case, {
                'work_order': {'reference': fields}, 'step/1': {'action': event, 'reward': 1}}))
        data = make_buckets(steps)
        cards, _, records = baseline.prepare(
            [dict(bucket=b, skill='Writing evidence') for b in build_tasks(data, 'OL01')], data, 'OL01')
        groups = partition_actions(cards, records)
        self.assertCountEqual([{r['source']['case'] for r in g.records} for g in groups],
                              [{'first', 'second'}, {'wrong', 'missing'}, {'other-section'}])
        shared, = [g for g in groups if any(r['source']['case'] == 'first' for r in g.records)]
        judged = []

        def reply(payload, meta):
            if meta['phase'] == 'verification':
                self.assertEqual(payload['rule']['event'], payload['record']['event'])
                judged.append(payload['record']['event']['arguments']['fields']['contact'])
                return {**finding(payload, 'support'), 'branch': 1}
            self.assertEqual(payload['action']['arguments'], {'section': 'b', 'fields': {
                'contact': {'reference': 'contact'}, 'note': 'fixed'}})
            return {'rules': [action_rule(payload)], 'unresolved': []}

        with tempfile.TemporaryDirectory() as tmp:
            refine_group(SimpleNamespace(pyramid_context='Public writing task'), 'OL01',
                         shared.cards, group_evidence(shared), shared.records, data['schema'], Path(tmp),
                         lambda _: Model(reply), 1, 0, family=shared.key)
            self.assertIn(action_rules.OL_BINDING, (Path(tmp) / 'SKILL.md').read_text())
        self.assertCountEqual(judged, ['Ann', 'Ben'])

    def test_workshop_mixed_archive_rebuilds_only_the_product_card(self):
        steps = []
        for case, target, submission in [('local', 'output:form_core', 'finish_work_order'),
                                         ('product', 'product-test', 'finish_work_order'),
                                         ('delivery', 'delivered', 'deliver')]:
            steps.extend(extract_steps('dependency', 'W01', case, {
                'initial': {'required_output': target},
                'step/1': {'action': {'name': 'inspect'}, 'observation': {'observation': {'available_outputs': []}}},
                'step/2': {'action': {'name': 'form_core'}, 'observation': {
                    'observation': {'available_outputs': ['output:form_core']}}},
                'step/3': {'action': {'name': submission}, 'observation': {'work_order_ended': True}},
                'terminal': {'task_success': True, 'correct_submission': True}}))
        with patch('algorithm.skillstate.python_replay.effect_buckets.evidence_channel', return_value=None):
            archive = make_buckets(steps)
            cards = [{'bucket': b, 'skill': 'Archived ' + b['id']} for b in build_tasks(archive, 'W01')]
        rebuilt = []
        proposed = set()

        def reply(payload, meta):
            if meta['phase'] == 'bucket_skill':
                rebuilt.append(payload['event']['name'])
                self.assertEqual([r['case'] for r in payload['evidence']], ['product'])
                return {'skill': 'The product handoff was accepted.'}
            if meta['phase'] == 'verification':
                self.assertNotIn('case_outcomes', payload)
                return {**finding(payload, 'support'), 'branch': 1}
            action = payload['action']['name']
            proposed.add(action)
            outcomes = payload['case_outcomes']
            self.assertTrue(all(r['kind'] == 'protocol_receipt' for r in outcomes))
            if action == 'finish_work_order':
                self.assertEqual([(r['case'], r['event']['name']) for r in outcomes], [('product', 'inspect')])
            if action == 'form_core':
                self.assertIn(('local', 'finish_work_order'), [(r['case'], r['event']['name']) for r in outcomes])
            return {'rules': [action_rule(payload)], 'unresolved': []}

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            args = SimpleNamespace(buckets=root / 'inputs.json', output=root / 'out', l1_root=root / 'archive',
                                   workers=1, gpu=0, max_reflections=0)
            args.buckets.write_text(json.dumps(archive))
            (args.l1_root / 'W01').mkdir(parents=True)
            saved = args.l1_root / 'W01' / 'skills.json'
            saved.write_text(json.dumps(cards))
            inputs = SimpleNamespace(family='dependency', pyramid_context='Public workshop protocol',
                                     training=lambda _: ['local', 'product', 'delivery'], training_id=str)
            run_instance(inputs, 'W01', args, lambda _: Model(reply))
            self.assertEqual(rebuilt, ['finish_work_order'])
            self.assertEqual(proposed, {'form_core', 'deliver', 'finish_work_order'})
            self.assertEqual(read(saved), cards)

    def test_semantic_records_keep_concrete_actions(self):
        event = {'tool': 'pack'}
        cards = [dict(bucket_id='B', event=event, n=2, skill='Observed packing', effect={})]
        rows = [dict(record_id=str(i), bucket_id='B', condition={'x': i}, task_event=event,
                     source={'event': {'name': 'click', 'arg': i}}) for i in range(2)]
        g, = partition(cards, rows)
        self.assertEqual(g.key, 'tool:pack')
        evidence = group_evidence(g)
        self.assertEqual(evidence['buckets'][0]['concrete_event_counts'], [['S1', 'E1', 1], ['S2', 'E2', 1]])
        self.assertEqual(list(evidence['concrete_events'].values()), [r['source']['event'] for r in rows])
        actions = partition_actions(cards, rows)
        self.assertEqual([g.records for g in actions], [[rows[0]], [rows[1]]])
        self.assertTrue(all(g.cards[0]['n'] == 1 for g in actions))
        for g in actions:
            scope = {'source_card_count': 2, 'group_count': 1, 'group_record_ids': [g.records[0]['record_id']]}
            self.assertEqual(g.cards[0]['evidence_scope'], scope)
            self.assertEqual(group_evidence(g)['buckets'][0]['evidence_scope'], scope)
            rule = action_rule({'buckets': g.cards, 'action': g.records[0]['source']['event']})
            self.assertIn('B (1 of 2 card records in this action)',
                          action_rules.render({'rules': [rule], 'unresolved': []}, g.cards))
        self.assertNotIn('evidence_scope', cards[0])
        for bad_cards, bad_rows in [(cards * 2, rows), (cards, rows[:1]), (cards, rows * 2),
                                     (cards, [{**rows[0], 'task_event': {'tool': 'seal'}}, rows[1]])]:
            with self.assertRaises(ValueError):
                partition(bad_cards, bad_rows)

    def test_pair_regressions_ignore_competing_rules(self):
        def candidate(labels):
            return {'policy': {'rules': [{'id': key} for key in labels]}, 'report': {'records': [
                {'record_id': '1', 'assessments': [answer(k, v) for k, v in labels.items()]}]}}
        before = candidate({'R1': 'support', 'R2': 'unknown'})
        self.assertEqual(pair_regressions(before, candidate({'R1': 'support', 'R2': 'conflict'})), [])
        for new, loss in [({'R2': 'support'}, 'removed'), ({'R1': 'unknown', 'R2': 'support'}, 'unknown')]:
            self.assertEqual(pair_regressions(before, candidate(new))[0]['lost_records'], {'1': loss})

    def test_transport_cost_includes_retries_and_missing_usage(self):
        with tempfile.TemporaryDirectory() as tmp:
            for i in (1, 2):
                call = Path(tmp, 'round-0', 'replay', 'pair', f'attempt-{i}', 'calls', '000001')
                call.mkdir(parents=True)
                (call / 'CALL_STATE.json').write_text(json.dumps({'metadata': {'phase': 'verification'}}))
                if i == 2:
                    (call / 'raw_response.json').write_text(json.dumps({'usage': {'prompt_tokens': 7, 'completion_tokens': 3}}))
            cost = usage(Path(tmp), CountedFactory(None))
            self.assertEqual((cost['requests_by_phase']['verification'], cost['retries'], cost['input_tokens'],
                              cost['output_tokens'], cost['missing_usage']), (2, 1, 7, 3, 1))

    def test_train_to_library_resume_and_invalid_scope(self):
        source = {'instance': 'GB01', 'case': 'H1', 'condition': {'gift_wrap': True}, 'refs': {},
                  'terminal_result': {'later_secret': 911}, 'missing_outcome_fields': []}
        data = make_buckets([{**source, 'action_id': str(i), 'event': {'tool': tool}, 'outcome': {'reward': score}}
                             for i, (tool, score) in enumerate([('pack', 1), ('pack', 0), ('second_action', 1)])])
        cards = [{'bucket': b, 'skill': 'Observed ' + b['id'], 'condition_ids': []} for b in build_tasks(data, 'GB01')]
        calls, produced = Counter(), {}
        proposals = set()
        counter_lock = Lock()
        both_actions = Barrier(2)
        def reply(payload, meta):
            phase = meta['phase']
            with counter_lock:
                calls[phase] += 1
                first_for_action = phase == 'propose' and payload['event_family'] not in proposals
                if first_for_action:
                    proposals.add(payload['event_family'])
            if first_for_action:
                both_actions.wait(timeout=10)
            if phase == 'verification':
                event = payload['rule']['event']
                self.assertEqual(event, payload['record']['event'])
                # A deliberately contradictory judge label must survive aggregation.
                initial = payload['rule']['branches'][0]['when'] == 'Gift wrap is requested.'
                return {**finding(payload, 'conflict' if initial and event['tool'] == 'pack' else 'support'), 'branch': 1}
            group = payload['event_family']
            tool = payload['action']['tool']
            local = payload.get('buckets', payload.get('l1_cards'))
            self.assertEqual({c['bucket_id'] for c in local}, {c['bucket']['id'] for c in cards if c['bucket']['event']['tool'] == tool})
            if phase == 'reflection':
                self.assertNotIn('trajectories', payload)
                self.assertNotIn('later_secret', json.dumps(payload))
                self.assertEqual(len(payload['failures']), 2)
            r = action_rule(payload, 'The recorded package requires the item.' if phase == 'reflection' else 'Gift wrap is requested.')
            value = {'rules': [r], 'unresolved': ['Model-authored uncertainty.']}
            produced[group] = value
            if first_for_action and tool == 'pack':
                return {**value, 'rules': [{**r, 'event': {'tool': 'unrelated'}}]}
            return value

        inputs = SimpleNamespace(family='multi_select', training=lambda _: [{'id': 'H1'}], training_id=lambda r: r['id'],
                                 pyramid_context='Public packing instructions')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            args = SimpleNamespace(buckets=root / 'b.json', output=root / 'out', l1_root=root / 'l1', workers=2,
                                   max_reflections=1, verify_l1='off')
            args.buckets.write_text(json.dumps(data))
            (args.l1_root / 'GB01').mkdir(parents=True)
            (args.l1_root / 'GB01' / 'skills.json').write_text(json.dumps(cards))
            run_instance(inputs, 'GB01', args, lambda _: Model(reply))
            self.assertEqual(calls, {'propose': 3, 'reflection': 1, 'verification': 5})
            folder = args.output / 'L2' / 'multi_select' / 'GB01'
            manifest = read(folder / 'manifest.json')
            library = folder / 'SKILL_LIBRARY.md'
            text = library.read_text(encoding='utf-8')
            self.assertEqual(len(manifest['groups']), 2)
            self.assertEqual([entry['directory'] for entry in manifest['selections']],
                             [group['directory'] for group in manifest['groups']])
            for entry in manifest['selections']:
                g = folder / entry['directory']
                selected = read(g / 'selected-policy.json')
                self.assertEqual(selected, produced[entry['event_family']])
                self.assertEqual(selected, read(g / entry['policy_source'])['value'])
                self.assertEqual(text.count((g / 'SKILL.md').read_text(encoding='utf-8')), 1)
                report = read(g / 'selected-verification.json')
                for c in report['rule_counts'].values():
                    self.assertEqual(sum(c.values()), len(report['records']))
            run_instance(inputs, 'GB01', args, lambda _: Model(self.fail))
            self.assertEqual(library.read_text(encoding='utf-8'), text)
            hits = sum(sum(read(folder / e['directory'] / 'cost.json')['cache_hits_this_invocation'].values()) for e in manifest['groups'])
            self.assertEqual(hits, 8)
            args.max_reflections = 0
            with self.assertRaisesRegex(ValueError, 'fresh output'):
                run_instance(inputs, 'GB01', args, lambda _: Model(self.fail))
            inputs.training = lambda _: [{'id': 'OTHER'}]
            with self.assertRaisesRegex(ValueError, 'only training cases'):
                run_instance(inputs, 'GB01', args, lambda _: Model(self.fail))

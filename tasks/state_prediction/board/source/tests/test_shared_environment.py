"""Small OFFLINE_ONLY fixtures, separate from frozen benchmark instances."""
from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from state_prediction_env import mechanism
from state_prediction_env.adapter import PuzzleAdapter
from state_prediction_env.core import advance, advance_integer, targets
from state_prediction_env.dataset import PuzzleDataset, instance_names
from state_prediction_env.instances import PuzzleInstance
from state_prediction_env.scoring import score
from state_prediction_env.session import PredictionSession, strict_json


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False), encoding='utf-8')


class SharedPuzzleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=os.environ.get('PUZZLE_ENV_TEST_TMPDIR'))
        self.root = Path(self.temp.name)
        self.data = self.root / 'OFFLINE_ONLY_suite/data'
        for name in ('P02', 'P07'):
            model = PuzzleInstance.load(name)
            self.fixture(self.data / name, model)
        self.legacy = self.root / 'OFFLINE_ONLY_legacy'
        self.fixture(self.legacy, PuzzleInstance.load('legacy_P01'))
        (self.legacy / 'private/author_config.json').unlink()
        write(self.legacy / 'private/true_rules.json', {'rules': {
            'g1': '翻转自身，其余不变。', 'g2': '翻转自身；若自身操作前为1，再翻转右邻。',
            'g3': '翻转自身；若自身操作前为1，再翻转左邻。'}})

    def tearDown(self):
        self.temp.cleanup()

    @staticmethod
    def fixture(folder, model):
        layout = {'instance_id': model.config['id'], 'rows': 3, 'columns': 3,
                  'state_order': 'ABCDEFGHI', 'tiles': [{'button': b, 'row': i//3+1, 'column': i%3+1,
                  'glyph': model.layout[i]} for i,b in enumerate('ABCDEFGHI')]}
        write(folder / 'public/layout.json', layout)
        questions = [{'id': 'T01', 'instance_id': model.config['id'], 'before': '110101010', 'button': 'A'},
                     {'id': 'T02', 'instance_id': model.config['id'], 'before': '001010110', 'button': 'F'}]
        (folder / 'public/test').mkdir(parents=True)
        (folder / 'public/test/instruction.md').write_text('OFFLINE_ONLY predict one board.', encoding='utf-8')
        (folder / 'public/test/questions.jsonl').write_text(''.join(json.dumps(q)+'\n' for q in questions), encoding='utf-8')
        write(folder / 'private/author_config.json', model.config)
        write(folder / 'private/answers.json', {q['id']: {'next_state': model.predict(q['before'], q['button']),
            'diagnostics': {'glyph': model.layout['ABCDEFGHI'.index(q['button'])], 'source_before': int(q['before']['ABCDEFGHI'.index(q['button'])]),
            'scope': 'OFFLINE_ONLY', 'transition': 'OFFLINE_ONLY'}} for q in questions})
        write(folder / 'public/training/learner_pack.json', {'instance_id': model.config['id'],
            'rows':3, 'columns':3, 'number_of_colors':2, 'tiles':layout['tiles'],
            'learning_task':{'initial_colors':'000000000','goal_colors':'111111111','click_budget':10},
            'trajectories':[{'id':'H01','terminal_reward':1,'source':'OFFLINE_ONLY'}]})

    def cli(self, *args, input=None):
        return subprocess.run([sys.executable, '-B', '-m', 'state_prediction_env', *map(str,args)],
            input=input, text=True, encoding='utf-8', capture_output=True,
            cwd=Path(__file__).resolve().parents[5], env=dict(os.environ,PYTHONIOENCODING='utf-8'))

    def test_four_update_families_share_one_engine(self):
        self.assertEqual(advance('100000000','A',('flip','right',6,'clip')), '010000000')
        self.assertEqual(advance('000000000','A',('flip','right',6,'clip')), '100000000')
        self.assertEqual(advance('000000000','A',('flip','right',5,'clip')), '110000000')
        self.assertEqual(advance('010000000','A',('flip','right',0,'clip')), '100000000')
        self.assertEqual(advance('000000000','A',('flip','right',15,'clip')), '110000000')
        self.assertEqual(advance('010000000','A',('flip','right',12,'clip')), '100000000')
        self.assertEqual(advance('000000000','A',('flip','right',3,'clip')), '110000000')

    def test_simultaneous_values_and_composite_neighbors(self):
        self.assertEqual(advance('110000000','A',('flip','right',6,'clip')), '000000000')
        after = advance('000000000','E',('flip','down_right',5,'clip'))
        self.assertEqual(after, '000011010')
        self.assertEqual(targets(4,'down_right'), [7,5])
        self.assertEqual(targets(0,'up_left'), [])
        self.assertEqual(advance('000000000','I',('flip','down_right',5,'clip')), '000000001')
        self.assertNotEqual(advance('000000000','I',('flip','down_right',5,'wrap')), '000000001')

    def test_integer_and_public_string_bit_order(self):
        self.assertEqual(advance_integer(0,0,('flip','self',10,'clip')),1)
        self.assertEqual(advance('000000000','A',('flip','self',10,'clip')),'100000000')

    def test_legacy_and_twelve_p01_are_distinct_configurations(self):
        early = PuzzleInstance.load('legacy_P01')
        current = PuzzleInstance.load('P01')
        self.assertNotEqual(early.layout, current.layout)
        self.assertEqual(early.predict('110000000','A'),mechanism.advance('110000000','A'))
        self.assertNotEqual(early.predict('110000000','A'),current.predict('110000000','A'))
        self.assertEqual(PuzzleInstance.from_data(self.legacy).layout,early.layout)

    def test_config_loading_does_not_mutate_other_instances(self):
        a=PuzzleInstance.load('P02');a.config['glyph_layout_A_to_I'][0]='changed'
        self.assertEqual(PuzzleInstance.load('P02').layout[0], 'g1')
        for name in ('../P02','missing'):
            with self.assertRaises(ValueError):PuzzleInstance.load(name)

    def test_shared_p01_public_name_keeps_distinct_dataset_identity(self):
        self.fixture(self.data / 'P01', PuzzleInstance.load('P01'))
        early = PuzzleInstance.from_data(self.legacy)
        current = PuzzleInstance.from_data(self.data, instance='P01')
        self.assertEqual(early.config['id'], current.config['id'])
        self.assertEqual(early.configuration_id, 'legacy_P01')
        self.assertEqual(current.configuration_id, 'P01')
        self.assertNotEqual(early.predict('110000000', 'A'),
                            current.predict('110000000', 'A'))
        # A current author configuration cannot silently reinterpret old P01.
        write(self.legacy / 'private/author_config.json', current.config)
        with self.assertRaises(ValueError):
            PuzzleInstance.from_data(self.legacy)

    def test_invalid_config_and_changed_public_layout_are_rejected(self):
        config=PuzzleInstance.load('P02').config
        bad=deepcopy(config);bad['rules']['g1']['neighbor_table_00_01_10_11'][0]=True
        with self.assertRaises(ValueError):PuzzleInstance(bad)
        bad=deepcopy(config);bad['rows']=2
        with self.assertRaises(ValueError):PuzzleInstance(bad)
        path=self.data/'P02/public/layout.json';layout=json.loads(path.read_text(encoding='utf-8'))
        layout['tiles'][0]['glyph']='g2';write(path,layout)
        with self.assertRaises(ValueError):PuzzleInstance.from_data(self.data,instance='P02')

    def test_suite_instance_and_prototype_roots(self):
        self.assertEqual(instance_names(self.data.parent),['P02','P07'])
        a=PredictionSession.load(self.data,'T01',instance='P02')
        b=PredictionSession.load(self.data/'P02','T01')
        self.assertEqual(a.initial(),b.initial())
        self.assertEqual(a.initial()['question']['action'], 'A')
        self.assertNotIn('button', a.initial()['question'])
        self.assertEqual(set(a.initial()['response_schema']), {'next_state'})
        for name in (None,'../P02','P01'):
            with self.assertRaises(ValueError):PredictionSession.load(self.data,'T01',instance=name)

    def test_public_sessions_and_prompts_never_read_rules_or_answers(self):
        original=Path.read_text
        def guarded(path,*args,**kwargs):
            if 'private' in path.parts or 'configs' in path.parts:raise AssertionError('author data was read')
            return original(path,*args,**kwargs)
        with patch.object(Path,'read_text',guarded):
            adapter=PuzzleAdapter(self.data)
            adapter.induction_messages('P02')
            ep=adapter.session('P02',adapter.questions('P02')[0])
            ep.messages('none','')
            ep.messages('skill','OFFLINE_ONLY')
            self.assertEqual(ep.step('{"next_state":"000000000"}')['observation'],{'recorded':True,'terminal':True})

    def test_hidden_rule_prompts_keep_layout_and_explain_the_click_value(self):
        from state_prediction_env import puzzle_prompts, run_qwen
        from state_prediction_env.dataset import CLICK_VALUE_GUIDE

        root = self.data / 'P02'
        # Exercise a frozen instruction written before the hint changed.
        (root / 'public/test/instruction.md').write_text(CLICK_VALUE_GUIDE, encoding='utf-8')
        for render in (puzzle_prompts.messages_for, run_qwen.messages_for):
            system, user = render(root, 'T01')
            self.assertIn(CLICK_VALUE_GUIDE, system['content'])
            payload = json.loads(user['content'])
            self.assertNotIn('rules', payload)
            layout = PuzzleDataset(root).layout()
            if render == puzzle_prompts.messages_for:
                self.assertTrue(system['content'].startswith(puzzle_prompts.layout_rules(layout)))
                self.assertNotIn('layout', payload)
            else:
                self.assertEqual(payload['layout'], layout)
            given, _ = render(root, 'T01', puzzle_prompts.rule_context(root))
            self.assertIn(CLICK_VALUE_GUIDE, given['content'])
        for kind, context in [('experiences', 'recorded moves'), ('skill', 'learned notes')]:
            system, _ = puzzle_prompts.messages_with_reference(root, 'T01', kind, context)
            self.assertIn(CLICK_VALUE_GUIDE, system['content'])
        self.assertIn(CLICK_VALUE_GUIDE, puzzle_prompts.INDUCTION_SYSTEM)
        self.assertNotIn("cells that were 0", puzzle_prompts.INDUCTION_SYSTEM)

    def test_given_rules_across_puzzle_entry_points(self):
        from state_prediction_env import puzzle_prompts, run_qwen

        for root in (self.data / 'P02', self.legacy):
            table = puzzle_prompts.context_for(root, 'given_rules')
            expected = PuzzleInstance.from_data(root).config['rules']
            self.assertEqual(set(table), set(expected))
            for glyph, row in table.items():
                self.assertEqual({k: row[k] for k in expected[glyph]}, expected[glyph])
                self.assertTrue(row['effect'])
            for render in (puzzle_prompts.messages_for, run_qwen.messages_for):
                direct = render(root, 'T01')
                system, user = render(root, 'T01', table)
                self.assertEqual(system, direct[0])
                payload = json.loads(user['content'])
                self.assertEqual(payload.pop('rules'), table)
                self.assertEqual(payload, json.loads(direct[1]['content']))
                self.assertIn('rules[glyph]', system['content'])
                self.assertNotIn(table['g1']['effect'], system['content'])
            for command in ('show', 'serve'):
                result = self.cli('--data', root, '--case', 'T01', command, '--condition', 'given_rules')
                self.assertEqual(result.returncode, 0, result.stderr)
                prompt = json.loads(result.stdout.splitlines()[0])
                self.assertEqual(prompt['rules'], table)
                self.assertIn('rules[glyph]', prompt['instruction'])

    def test_strict_format_and_single_submission_are_preserved(self):
        bad=['{}','null','[]','{"next_state":0}','{"next_state":"00000000"}',
             '{"next_state":"000000000","reason":"guess"}', '{"next_state":"000000002"}','{"next_state":"000000000","next_state":"111111111"}',
             '```json\n{"next_state":"000000000"}\n```','{"next_state":NaN}']
        for text in bad:
            env=PredictionSession.load(self.legacy,'T01')
            self.assertFalse(env.submit_text(text)['recorded'])
            with self.assertRaises(RuntimeError):env.submit_text('{"next_state":"000000000"}')
        with self.assertRaises(ValueError):strict_json('{"a":1,"a":2}')

    def test_adapter_has_no_fixed_twenty_twelve_counts(self):
        adapter=PuzzleAdapter(self.data)
        self.assertEqual(len(adapter.training('P02')),1)
        self.assertEqual(len(adapter.questions('P02')),2)
        self.assertTrue(adapter.success(adapter.training('P02')[0]))
        question=adapter.questions('P02')[0]
        ep=adapter.session('P02',question)
        with self.assertRaises(RuntimeError):ep.grade()
        gold=PuzzleDataset(self.data,instance='P02').answers()['T01']['next_state']
        ep.step(json.dumps({'next_state':gold}))
        self.assertTrue(ep.grade()['success'])
        with self.assertRaises(RuntimeError):ep.step(json.dumps({'next_state':gold}))

    def test_missing_unusable_output_is_not_replaced(self):
        adapter=PuzzleAdapter(self.data)
        ep=adapter.session('P07',adapter.questions('P07')[0])
        event=ep.step('{"next_state":"000000000"}',usable=False)
        self.assertIsNone(event['call'])
        self.assertFalse(ep.grade()['success'])

    def test_exact_scoring_missing_invalid_and_duplicate(self):
        answers=PuzzleDataset(self.data,instance='P02').answers()
        rows=[{'id':k,'next_state':v['next_state']} for k,v in answers.items()]
        self.assertEqual(score(self.data,rows,instance='P02')['accuracy'],1)
        self.assertEqual(score(self.data,rows[:1],instance='P02')['missing_predictions'],1)
        extra = [dict(row, reason='guess') for row in rows]
        self.assertEqual(score(self.data,extra,instance='P02')['correct'], 0)
        bad=deepcopy(rows);bad[0]['next_state']=0
        self.assertEqual(score(self.data,bad,instance='P02')['invalid_predictions'],1)
        with self.assertRaises(ValueError):score(self.data,rows+rows,instance='P02')

    def test_cli_uses_the_same_single_submission_interface(self):
        result=self.cli('--data',self.data,'instances')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout)['instances'],['P02','P07'])
        result=self.cli('--data',self.data,'--instance','P02','--case','T01','serve',
            input='{"next_state":"000000000"}\n{"next_state":"111111111"}\n')
        self.assertEqual(result.returncode,0,result.stderr)
        rows=[json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual(len(rows),2)
        self.assertEqual(rows[1],{'recorded':True,'terminal':True})

    def test_public_interface_import_has_no_author_or_model_modules(self):
        code="import sys; from state_prediction_env.session import PredictionSession; assert not any(x in sys.modules for x in ('torch','transformers','state_prediction_env.core','state_prediction_env.instances'))"
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=Path(__file__).resolve().parents[5],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)


if __name__=='__main__':
    unittest.main()

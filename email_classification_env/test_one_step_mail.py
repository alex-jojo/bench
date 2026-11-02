import tempfile
import unittest
from pathlib import Path
from bench import ROOT, write_json
from one_step_mail import OneStepEmailEnvironment, ONE_STEP_TOOLS


class OneStepEmailTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='one-step-test-', dir=ROOT)
        self.data = Path(self.temp.name)
        write_json(self.data / 'public/mailbox.json', {'messages': [
            {'id': 'H01', 'subject': '完整邮件', 'body': '系统故障，客户受影响，没有替代方案。'}]})
        write_json(self.data / 'designer/answer_key.json', {'expected_priorities': {'H01': 'P0'}})

    def tearDown(self):
        self.temp.cleanup()

    def test_initial_observation_contains_full_email_without_answer(self):
        env = OneStepEmailEnvironment(self.data)
        observation = env.observation()
        self.assertEqual(observation['email']['id'], 'H01')
        self.assertIn('没有替代方案', observation['email']['body'])
        self.assertNotIn('expected_priorities', observation)
        self.assertNotIn('priority', observation['email'])
        self.assertEqual([tool['name'] for tool in ONE_STEP_TOOLS], ['submit_priority'])

    def test_direct_submission_ends_without_reading_tool(self):
        env = OneStepEmailEnvironment(self.data)
        result = env.call('submit_priority', {'email_id': 'H01', 'priority': 'P0'})
        self.assertTrue(result['recorded'])
        self.assertTrue(result['terminal'])
        self.assertEqual(env.calls, 1)
        self.assertEqual(env.end_reason, 'submitted')
        self.assertNotIn('reference_priority', result)

    def test_wrong_label_is_kept_and_ends_episode(self):
        env = OneStepEmailEnvironment(self.data)
        env.call('submit_priority', {'email_id': 'H01', 'priority': 'P3'})
        self.assertTrue(env.closed)
        self.assertEqual(env.predictions['H01']['priority'], 'P3')
        self.assertEqual(env.save()['accuracy'], 0)
        self.assertIn('error', env.call('submit_priority', {'email_id': 'H01', 'priority': 'P0'}))
        self.assertEqual(env.calls, 1)

    def test_invalid_action_has_no_retry_budget(self):
        env = OneStepEmailEnvironment(self.data)
        result = env.call('read_email', {'email_id': 'H01'})
        self.assertIn('error', result)
        self.assertTrue(result['terminal'])
        self.assertTrue(env.closed)
        self.assertEqual(env.calls, 1)
        self.assertEqual(env.save()['submitted'], 0)

    def test_multiple_emails_are_rejected(self):
        write_json(self.data / 'public/mailbox.json', {'messages': [{'id': 'H01'}, {'id': 'H02'}]})
        with self.assertRaises(ValueError):
            OneStepEmailEnvironment(self.data)


if __name__ == '__main__':
    unittest.main()

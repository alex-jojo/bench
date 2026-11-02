import tempfile
import unittest
from pathlib import Path
from bench import ROOT, write_json
from single_mail_react import SingleEmailEnvironment, SINGLE_TOOLS


class SingleEmailTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='single-email-test-', dir=ROOT)
        self.data = Path(self.temp.name)
        write_json(self.data / 'public/mailbox.json', {'messages': [
            {'id': 'H01', 'subject': '邮件事实', 'body': '系统故障，客户受影响，没有替代方案。'}]})
        write_json(self.data / 'designer/answer_key.json', {'expected_priorities': {'H01': 'P0'}})

    def tearDown(self):
        self.temp.cleanup()

    def test_only_two_single_email_tools(self):
        self.assertEqual([tool['name'] for tool in SINGLE_TOOLS], ['read_email', 'submit_priority'])
        env = SingleEmailEnvironment(self.data)
        self.assertEqual(env.observation()['email_id'], 'H01')
        self.assertIn('error', env.call('list_emails', {}))

    def test_read_is_required_and_submission_ends_without_label_feedback(self):
        env = SingleEmailEnvironment(self.data)
        self.assertIn('error', env.call('submit_priority', {'email_id': 'H01', 'priority': 'P0'}))
        self.assertFalse(env.closed)
        self.assertIn('body', env.call('read_email', {'email_id': 'H01'}))
        result = env.call('submit_priority', {'email_id': 'H01', 'priority': 'P0'})
        self.assertTrue(result['terminal'])
        self.assertTrue(env.closed)
        self.assertEqual(env.end_reason, 'submitted')
        self.assertNotIn('reference_priority', result)
        self.assertEqual(env.save()['accuracy'], 1)

    def test_wrong_prediction_is_preserved_and_terminal(self):
        env = SingleEmailEnvironment(self.data)
        env.call('read_email', {'email_id': 'H01'})
        result = env.call('submit_priority', {'email_id': 'H01', 'priority': 'P3'})
        self.assertTrue(result['recorded'])
        self.assertTrue(result['terminal'])
        self.assertEqual(env.predictions['H01']['priority'], 'P3')
        self.assertEqual(env.save()['accuracy'], 0)

    def test_fresh_environment_has_no_previous_task_state(self):
        first = SingleEmailEnvironment(self.data)
        first.call('read_email', {'email_id': 'H01'})
        first.call('submit_priority', {'email_id': 'H01', 'priority': 'P0'})
        second = SingleEmailEnvironment(self.data)
        self.assertFalse(second.closed)
        self.assertFalse(second.has_read)
        self.assertEqual(second.calls, 0)
        self.assertEqual(second.predictions, {})
        self.assertIn('error', second.call('read_email', {'email_id': 'H02'}))

    def test_batch_input_is_rejected(self):
        write_json(self.data / 'public/mailbox.json', {'messages': [{'id': 'H01'}, {'id': 'H02'}]})
        with self.assertRaisesRegex(ValueError, 'exactly one'):
            SingleEmailEnvironment(self.data)


if __name__ == '__main__':
    unittest.main()

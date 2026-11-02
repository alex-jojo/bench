import argparse
import json
import tempfile
import unittest
from pathlib import Path
from bench import ROOT, read_json
from react_qwen import parse_decision, run

class ReActTests(unittest.TestCase):
    def test_explicit_decision_parser(self):
        obj={"thought":"先读取邮件正文。","action":{"name":"read_email","arguments":{"email_id":"M001"}}}
        self.assertEqual(parse_decision(json.dumps(obj,ensure_ascii=False)),obj)
        fence=chr(96)*3
        self.assertEqual(parse_decision(fence+"json\n"+json.dumps(obj)+"\n"+fence),obj)

    def test_parser_rejects_missing_or_unbounded_thought(self):
        for obj in [
            {"action":{"name":"finish","arguments":{}}},
            {"thought":"","action":{"name":"finish","arguments":{}}},
            {"thought":"x"*601,"action":{"name":"finish","arguments":{}}},
            {"thought":"结束","action":{"name":"finish","arguments":{}},"extra":True},
        ]:
            with self.assertRaises(ValueError):
                parse_decision(json.dumps(obj))

    def test_react_loop_uses_actual_backend_observations(self):
        actions=[
            {"thought":"需要获取当前邮件事实。","action":{"name":"read_email","arguments":{"email_id":"M001"}}},
            {"thought":"根据提供的政策提交类别。","action":{"name":"submit_priority","arguments":{"email_id":"M001","priority":"P0"}}},
            {"thought":"本批邮件均已提交。","action":{"name":"finish","arguments":{}}},
        ]
        iterator=iter(actions)
        def complete(*args):
            return {"choices":[{"message":{"content":json.dumps(next(iterator),ensure_ascii=False)},
                                "finish_reason":"stop"}],"model":"TEST-MOCK"}
        with tempfile.TemporaryDirectory(prefix="react-test-",dir=ROOT) as tmp:
            args=argparse.Namespace(data=ROOT/"data",out=Path(tmp)/"run",
                policy_mode="given",skill=None,max_calls=20,limit=1,feedback="record_only",
                model="TEST-MOCK",base_url="http://localhost:18008/v1",max_tokens=512,max_steps=10,
                api_key_env="UNUSED_TEST_API_KEY",timeout=10)
            report=run(args,complete=complete)
            self.assertEqual(report["accuracy"],1)
            self.assertEqual(report["tool_calls"],3)
            steps=read_json(args.out/"react_steps.json")["steps"]
            self.assertIn("body",steps[0]["observation"])
            self.assertNotIn("reference_priority",steps[1]["observation"])
            self.assertTrue((args.out/"react_trace.md").exists())

if __name__=="__main__":
    unittest.main(verbosity=2)

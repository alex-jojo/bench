"""Offline coverage of the minimal OL comparison and its single-completion transport."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import Mock

from experiments.four_systems.ol_v1_id_only import OriginalLetter, completion_turn
from multi_select.scenarios import OPTION_GUIDANCE, with_option_guidance
from onboarding_letter_env.core import COMPANIES, FIELDS, data_for


class OriginalLetterTests(unittest.TestCase):
    def test_orders_and_replay(self):
        for company in COMPANIES:
            env = OriginalLetter(company)
            keys = json.loads((data_for(company) / "private/answers.json").read_bytes())
            policy = (data_for(company) / "private/policy.txt").read_text(encoding="utf-8").strip()
            self.assertEqual(env.rules(), policy)
            for case in env.tests:
                with self.subTest(company=company, case=case["id"]):
                    msgs = env.case_opening(case, "given_rules", env.rules(), show_step_rewards=False)
                    self.assertIn("### Historical records", msgs[0]["content"])
                    self.assertEqual(msgs[0]["content"].count(OPTION_GUIDANCE), 1)
                    self.assertIn("observation.reward", msgs[0]["content"])
                    self.assertNotIn("write_section", msgs[0]["content"])
                    self.assertNotIn("Observed draft now:", msgs[1]["content"])
                    direct = env.case_opening(case, "direct", "", show_step_rewards=False)
                    self.assertEqual(len(direct), 2)
                    self.assertEqual(direct[0], msgs[0])
                    self.assertNotIn("### Reference material", direct[1]["content"])
                    self.assertEqual(msgs[1]["content"], direct[1]["content"] +
                                     "\n\n### Reference material (rules)\n\n" + policy)
                    self.assertEqual(len([x for x in msgs[1]["content"].splitlines()
                                          if x.startswith("| ") and " = " in x]), 8)
                    session, _ = env.start(case)
                    ev, _, _ = env.step(session, '{"tool":"add_section","arguments":{"section":"a","fields":{}}}', True)
                    self.assertFalse(ev["ok"])
                    for key in keys[case["id"]]:
                        call = json.dumps({"tool": "add_section", "arguments": {"section": key}})
                        ev, following, done = env.step(session, call, True)
                        self.assertFalse(done)
                        self.assertTrue(ev["ok"])
                        self.assertEqual(ev["draft"][-1], key)
                        visible = json.loads(following.split("\n", 1)[1])
                        self.assertNotIn("reward", visible)
                        self.assertEqual(visible["draft"][-1], {
                            "section": key, "fields": {k: case["reference"][k] for k in FIELDS[key]}})
                    _, _, done = env.step(session, '{"tool":"submit","arguments":{}}', True)
                    self.assertTrue(done)
                    self.assertTrue(env.grade(session, case)["task_success"])

    def test_training_conversations_and_retrospective_scores(self):
        from algorithm.skill_state import public_events, training_text
        from experiments.four_systems.trajectories import trajectory
        from multi_select.structured_history import CHAT_FILE, structured_record
        from onboarding_letter_env.export import turns
        from onboarding_letter_env.fixtures import order
        from onboarding_letter_env.recover import flags_from_order, recover_messages
        from skill_experiments.family_inputs import FamilyInputs

        for company in COMPANIES:
            env = OriginalLetter(company)
            inputs = FamilyInputs("multi_select", company, protocol="interactive")
            pooled = inputs.induction_messages(company)
            demo = env.case_opening(env.tests[0], "direct20", "", show_step_rewards=False)
            self.assertEqual(len(demo), 2)
            self.assertEqual(len(pooled), 2)
            current, evidence = demo[1]["content"].split("\n\n### Reference material (experiences)\n\n")
            self.assertEqual(evidence, pooled[1]["content"])
            self.assertEqual(list(map(json.loads, evidence.splitlines())), env.train)
            self.assertEqual([demo[0], {"role": "user", "content": current}], env.case_opening(
                env.tests[0], "direct", "", show_step_rewards=False))
            self.assertEqual(len(env.train), 20)
            self.assertEqual(sum(r["outcome"]["task_success"] for r in env.train), 10)
            chats = list(map(json.loads, inputs.history_path.with_name(CHAT_FILE).read_bytes().splitlines()))
            for idx, (row, record) in enumerate(zip(chats, env.train, strict=True), 1):
                self.assertEqual(record, structured_record(company, row))
                rid = row["id"]
                with self.subTest(company=company, case=rid):
                    flags = flags_from_order(row["messages"][1]["content"])
                    bits = "".join(str(int(v)) for v in flags.values())
                    case = order(rid, bits, 20 + idx)
                    live = env.case_opening(case, "direct", "", show_step_rewards=False)
                    # Check the sole prompt addition, then replay the original request verbatim.
                    archived = row["messages"][0]
                    self.assertEqual(live[0], {**archived, "content": with_option_guidance(archived["content"])})
                    live[0] = archived
                    session, _ = env.start(case)
                    self.assertTrue(4 <= len(row["steps"]) <= 8)
                    log = []
                    for replay, step in zip(turns(row), row["steps"], strict=True):
                        self.assertEqual(replay["request"]["messages"], live)
                        self.assertEqual(replay["reward"], step["observation"]["reward"])
                        self.assertEqual(replay["points"], step["points"])
                        action = json.dumps(step["action"], separators=(",", ":"))
                        self.assertEqual(replay["response"]["choices"][0]["text"], action)
                        event, visible, done = env.step(session, action, True)
                        self.assertEqual(replay["event"], event)
                        self.assertNotIn("reward", json.loads(visible.split("\n", 1)[1]))
                        live.append({"role": "assistant", "content": action})
                        if not done:
                            live.append({"role": "user", "content": visible})
                        log.append(dict(usable=True, action=action, event=event,
                                        reward=step["observation"]["reward"]))
                    self.assertEqual(live, row["messages"])
                    self.assertNotIn("### Reference material", live[1]["content"])
                    self.assertEqual(session.status, "submitted")
                    self.assertEqual(trajectory(company, case, log, {"exact": row["task_success"]},
                                                messages=live), {**record, "source": "model_interaction"})
                    single = inputs.induction_messages(company, rid)
                    self.assertEqual(len(single), 2)
                    self.assertEqual(json.loads(single[1]["content"]), record)
                    self.assertIn(record["initial"]["request"], live[1]["content"])
                    events = public_events(training_text(inputs, company, rid))
                    self.assertEqual([events[f"step/{n+1}"] for n in range(len(log))], row["steps"])
            self.assertEqual(len(recover_messages(chats)), 8)
            self.assertEqual(recover_messages(env.train), recover_messages(chats))

    def test_original_completion_boundary_and_payload(self):
        client, tokenizer = Mock(), Mock()
        tokenizer.apply_chat_template.return_value = [100, 101]
        settings = SimpleNamespace(model="Qwen3-4B", temperature=.6, top_p=.95, top_k=20, context_window=32768)
        for text, reason, expected in (("text</think> {}", "stop", True),
                                       ("text</think> {}", "length", False), ("{}", "stop", False),
                                       ("</think></think> {}", "stop", False)):
            with TemporaryDirectory() as tmp:
                client.completions.create.return_value.model_dump.return_value = {
                    "model": settings.model, "usage": {"prompt_tokens": 2},
                    "choices": [{"text": text, "finish_reason": reason}]}
                result = completion_turn(client, settings, [], 8192, 123, Path(tmp), tokenizer=tokenizer)
                self.assertEqual(result[1], expected)
                client.completions.create.assert_called_with(
                    model=settings.model, prompt=[100, 101], max_tokens=8192, seed=123,
                    temperature=.6, top_p=.95, n=1, extra_body={"top_k": 20, "stop_token_ids": [151645, 151643]})

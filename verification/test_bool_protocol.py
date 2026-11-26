"""Cross-environment regression checks for the balanced model protocol."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from skill_experiments.bool_protocol import parse_label, public_replay

ROOT = Path(__file__).resolve().parents[1]
HEADINGS = ("1. Task Definition", "2. Output Contract", "3. Shared Public Task Structure",
            "4. Feedback Semantics", "5. Reference Context", "6. Initial Observation")


class BooleanProtocolTest(unittest.TestCase):
    def test_trace2skill_public_structure(self):
        from skill_experiments.bool_protocol import public_structure
        from skill_experiments.bool_skills import evidence
        from order_checkout_env.public_structure import PUBLIC_STRUCTURE as checkout

        for family in ("MX", "OD", "CO", "HT"):
            instance = family + "01"
            adapter = evidence(instance)
            structure = checkout if family == "OD" else public_structure(family)
            prompts = [(row["id"], adapter.analysis_messages(row)[0]["content"])
                       for row in adapter.training(instance)]
            prompts.extend((stage, adapter.evolution_system(stage))
                           for stage in ("map", "merge", "translation", "verification"))
            for stage, prompt in prompts:
                with self.subTest(instance=instance, stage=stage):
                    expected = (adapter.text("shared_public_semantics.txt").strip()
                                if family == "MX" and stage not in ("translation", "verification")
                                else structure)
                    self.assertIn(expected, prompt)

    def test_stored_trajectories_are_the_skill_inputs(self):
        from skill_experiments.bool_skills import evidence
        from skill_experiments.bool_protocol import INPUT_FIELDS, skill_outcome

        hotels = json.loads((ROOT / "hotel_booking_env/historical_references.json").read_bytes())
        for family, field in INPUT_FIELDS.items():
            for number in range(1, 13):
                instance = f"{family}{number:02}"
                with self.subTest(instance=instance):
                    if family == "HT":
                        stored = hotels[instance]["history"]
                    else:
                        if family == "CO":
                            path = ROOT / "code_review_routing_pilot/data12_balanced" / instance / "public/training20.jsonl"
                        else:
                            suite = "mail" if family == "MX" else "order"
                            folder = ROOT / "storage/balanced_mail_order_en_v1" / suite / "instances" / instance
                            path = folder / "training20/trajectories.jsonl"
                            if family == "OD":
                                self.assertEqual(path.read_bytes(), (folder / "public/training20.jsonl").read_bytes())
                        stored = [json.loads(line) for line in path.read_bytes().splitlines()]
                    self.assertEqual([r["id"] for r in stored], [f"H{i:02}" for i in range(1, 21)])
                    self.assertEqual(sum(map(skill_outcome, stored)), 10)
                    for row in stored:
                        self.assertEqual(set(row["initial_observation"]), {"task", field, "options"})
                    self.assertEqual(stored, evidence(instance).training(instance))

    def test_published_mx_extraction_inputs(self):
        from skill_experiments.bool_skills import evidence

        for number in range(1, 13):
            instance = f"MX{number:02d}"
            with self.subTest(instance=instance):
                adapter = evidence(instance)
                rows = adapter.training(instance)
                expected = {("qwen_one", tuple(row["id"] for row in rows)): adapter.induction_messages(instance)}
                for row in rows:
                    trace = row["id"]
                    expected["qwen_twenty", (trace,)] = adapter.induction_messages(instance, trace)
                    expected["trace2skill", (trace,)] = adapter.analysis_messages(row)
                path = ROOT / "bool" / "skill-inputs" / "MX" / f"{instance}.jsonl"
                records = [json.loads(line) for line in path.read_bytes().splitlines()]
                self.assertEqual(len(records), len(expected))
                for record in records:
                    key = (record["method"], tuple(record["history_ids"]))
                    self.assertEqual(record["messages"], expected.pop(key), key)
                self.assertFalse(expected)

    def test_learned_skill_is_user_reference(self):
        from skill_experiments.bool_downstream import public_cases
        from skill_experiments.bool_protocol import messages
        from skill_experiments.bool_skills import evidence

        skill = '  Apply "first match".\nPreserve spacing.  '
        for family in ("MX", "OD", "CO", "HT"):
            for number in range(1, 13):
                instance = f"{family}{number:02}"
                for observation in public_cases(instance, evidence(instance)).values():
                    system, user = messages(family, observation, "skill", skill)
                    self.assertEqual(system, messages(family, observation)[0])
                    body = json.loads(user["content"])
                    self.assertEqual(body.pop("reference_context"), {"kind": "skill", "content": skill})
                    self.assertEqual(body, observation)

    def test_exact_json_contract(self):
        options = ["P0", "P1", "P2", "P3"]
        self.assertEqual(parse_label(' { "label": "P3" } ', options), "P3")
        for invalid in ('P0', '"P0"', '["label","P0"]', '{"label":"P0","label":"P1"}',
                        '{"hotel":"P0"}', '{"label":"P4"}', '{"label":"p0"}', '{"label":"P0","why":""}',
                        '{"label":["P0"]}', '{"label":"P0"} extra'):
            with self.subTest(invalid=invalid):
                self.assertIsNone(parse_label(invalid, options))

    def test_public_replay_accepts_older_records(self):
        rows = [
            {"step": i, "thought": "old note", "action": {"name": "submit", "arguments": {"reason": "recorded"}},
             "observation": {"label_correct": correct}}
            for i, correct in enumerate([True, False], 1)
        ]
        record = {"id": "H01", "steps": rows}
        public = public_replay(record)
        self.assertEqual(public["id"], record["id"])
        for original, step in zip(rows, public["steps"]):
            self.assertIn("thought", original)
            self.assertEqual(step, {k: v for k, v in original.items() if k != "thought"})
        self.assertEqual(public_replay(public), public)

    def test_skill_messages_use_the_same_one_step_schema(self):
        from skill_experiments.bool_skills import evidence
        from skill_experiments.skillrefiner import inputs

        fields = {"MX": "email", "OD": "order", "CO": "path", "HT": "trip"}
        for family, field in fields.items():
            instance = family + "01"
            with self.subTest(instance=instance):
                adapter = evidence(instance)
                rows = adapter.training(instance)
                self.assertEqual(len(rows), 20)
                self.assertEqual(sum(adapter.success(row) for row in rows), 10)
                pooled = adapter.induction_messages(instance)[1]["content"]
                self.assertEqual([json.loads(s) for s in pooled.splitlines() if s.startswith("{")], rows)
                refiner = [json.loads(line) for line in inputs(adapter, instance)["traces.jsonl"].splitlines()]
                for row, serialized in zip(rows, refiner):
                    self.assertEqual(set(row), {"id", "initial_observation", "steps"})
                    self.assertEqual(set(row["initial_observation"]), {"task", field, "options"})
                    step, = row["steps"]
                    self.assertEqual(set(step), {"action", "observation"})
                    self.assertEqual(set(step["action"]), {"label"})
                    self.assertEqual(set(step["observation"]), {"correct"})
                    self.assertIs(type(step["observation"]["correct"]), bool)
                    self.assertIn(step["action"]["label"], row["initial_observation"]["options"])
                    self.assertEqual(json.loads(serialized["spans"][0]["output_text"]), row)
                    single = adapter.induction_messages(instance, row["id"])[1]["content"]
                    self.assertEqual(json.loads(single.splitlines()[-1]), row)
                    analysis = adapter.analysis_messages(row)[1]["content"]
                    record = analysis.split("<agent_log>", 1)[1].split("</agent_log>", 1)[0]
                    self.assertEqual(json.loads(record), row)

    def test_native_entry_points(self):
        commands = [
            ["-m", "email_classification_env", "--instance", "MX01", "--case", "Q01", "messages"],
            ["-m", "order_checkout_env", "messages", "--instance", "OD01", "--case", "Q01"],
            ["code_review_routing_pilot/episode.py", "prompt", "CO01", "Q01", "--balanced"],
            ["-m", "hotel_booking_env", "messages", "HT01", "Q01"],
        ]
        for command in commands:
            first_system = first_observation = None
            for condition in ("direct", "given_rules", "direct20"):
                with self.subTest(command=command, condition=condition):
                    system, user = json.loads(subprocess.check_output(
                        [sys.executable, "-B", *command, "--condition", condition], cwd=ROOT))
                    self.assertEqual((system["role"], user["role"]), ("system", "user"))
                    for message, headings in ((system, HEADINGS[:4]), (user, HEADINGS[4:])):
                        actual = [line for line in message["content"].splitlines() if line in HEADINGS]
                        self.assertEqual(actual, list(headings))
                    context, observation = user["content"].split("\n\n6. Initial Observation\n")
                    self.assertEqual(len(json.loads(observation)["options"]), 4)
                    if condition == "direct":
                        self.assertEqual(context, HEADINGS[4] + "\nNo additional reference is provided.")
                        first_system, first_observation = system["content"], observation
                    else:
                        self.assertEqual((system["content"], observation), (first_system, first_observation))
                    if condition == "direct20":
                        history = [json.loads(line) for line in context.splitlines() if line.startswith("{")]
                        self.assertEqual([r["id"] for r in history], [f"H{i:02}" for i in range(1, 21)])
                        field, = set(json.loads(observation)) & {"email", "order", "path", "trip"}
                        self.assertIn("without model rollouts", context)
                        for record in history:
                            self.assertEqual(set(record), {"id", "input", "submitted", "feedback"})
                            self.assertEqual(set(record["input"]), {field})
                            self.assertIn(record["submitted"], json.loads(observation)["options"])
                            self.assertEqual(set(record["feedback"]), {"correct"})
                            self.assertIs(type(record["feedback"]["correct"]), bool)

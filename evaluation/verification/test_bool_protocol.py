"""Cross-environment regression checks for the balanced model protocol."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from skill_experiments.bool_protocol import parse_label, public_replay

ROOT = Path(__file__).resolve().parents[2]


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

        hotels = json.loads((ROOT / "tasks/boolean/hotel-booking/source/historical_references.json").read_bytes())
        for family, field in INPUT_FIELDS.items():
            for number in range(1, 13):
                instance = f"{family}{number:02}"
                with self.subTest(instance=instance):
                    if family == "HT":
                        stored = hotels[instance]["history"]
                    else:
                        if family == "CO":
                            path = ROOT / "tasks/boolean/code-review-routing/source/data12_balanced" / instance / "public/training20.jsonl"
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

    def test_archived_mx_inputs_preserve_the_training_evidence(self):
        from skill_experiments.bool_skills import evidence

        for number in range(1, 13):
            instance = f"MX{number:02d}"
            with self.subTest(instance=instance):
                adapter = evidence(instance)
                rows = adapter.training(instance)
                by_id = {row["id"]: row for row in rows}
                path = ROOT / "tasks/boolean/suite" / "skill-inputs" / "MX" / f"{instance}.jsonl"
                records = [json.loads(line) for line in path.read_bytes().splitlines()]
                expected = {("qwen_one", tuple(by_id))}
                expected.update((method, (ident,)) for method in ("qwen_twenty", "trace2skill") for ident in by_id)
                for record in records:
                    method, ids = record["method"], tuple(record["history_ids"])
                    expected.remove((method, ids))
                    if method == "trace2skill":
                        row = by_id[ids[0]]
                        current = adapter.analysis_messages(row)
                        if adapter.success(row):
                            # The archive predates the change to success analysis. Both versions
                            # must still carry the identical recorded submission and feedback.
                            archived = record["messages"]
                            self.assertIn("not a task-specific detail", archived[0]["content"])
                            for system, user in (archived, current):
                                self.assertEqual((system["role"], user["role"]), ("system", "user"))
                                log = user["content"].split("<agent_log>", 1)[1].split("</agent_log>", 1)[0]
                                self.assertEqual(json.loads(log), row)
                        else:
                            self.assertEqual(record["messages"], current)
                    else:
                        evidence_rows = [json.loads(line) for line in record["messages"][1]["content"].splitlines()]
                        self.assertEqual(evidence_rows, [by_id[ident] for ident in ids])
                self.assertFalse(expected)

    def test_learned_skill_is_user_reference(self):
        from skill_experiments.bool_downstream import public_cases
        from skill_experiments.bool_protocol import INPUT_FIELDS, messages
        from skill_experiments.bool_skills import evidence

        skill = '  Apply "first match".\nPreserve spacing.  '
        for family in ("MX", "OD", "CO", "HT"):
            for number in range(1, 13):
                instance = f"{family}{number:02}"
                for observation in public_cases(instance, evidence(instance)).values():
                    family_field = INPUT_FIELDS[family]
                    system, user = messages(family, observation, "skill", skill)
                    self.assertEqual(system, messages(family, observation)[0])
                    body = json.loads(user["content"])
                    self.assertEqual(body.pop("reference_context"), {"kind": "skill", "content": skill})
                    self.assertEqual(body, {family_field: observation[family_field]})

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
                compact = [json.loads(line) for line in pooled.splitlines()]
                self.assertEqual(len(compact), 20)
                refiner = [json.loads(line) for line in inputs(adapter, instance)["traces.jsonl"].splitlines()]
                for row, serialized, item in zip(rows, refiner, compact, strict=True):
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
                    self.assertEqual(json.loads(single), item)
                    self.assertEqual(item, {"id": row["id"], "input": {field: row["initial_observation"][field]},
                                            "submitted": step["action"]["label"], "feedback": step["observation"]})
                    analysis = adapter.analysis_messages(row)[1]["content"]
                    record = analysis.split("<agent_log>", 1)[1].split("</agent_log>", 1)[0]
                    self.assertEqual(json.loads(record), row)

    def test_native_entry_points(self):
        commands = [
            ["-m", "email_classification_env", "--instance", "MX01", "--case", "Q01", "messages"],
            ["-m", "order_checkout_env", "messages", "--instance", "OD01", "--case", "Q01"],
            ["tasks/boolean/code-review-routing/source/episode.py", "prompt", "CO01", "Q01", "--balanced"],
            ["-m", "hotel_booking_env", "messages", "HT01", "Q01"],
        ]
        for command in commands:
            first_system = first_observation = None
            for condition in ("direct", "given_rules", "direct20"):
                with self.subTest(command=command, condition=condition):
                    system, user = json.loads(subprocess.check_output(
                        [sys.executable, "-B", *command, "--condition", condition], cwd=ROOT))
                    self.assertEqual((system["role"], user["role"]), ("system", "user"))
                    body = json.loads(user["content"])
                    self.assertEqual(list(body)[-1], "reference_context")
                    ref = body.pop("reference_context")
                    if condition == "direct":
                        self.assertEqual(ref, {"kind": "none", "content": None})
                        first_system, first_observation = system["content"], body
                    else:
                        self.assertEqual((system["content"], body), (first_system, first_observation))
                    if condition == "direct20":
                        self.assertEqual(ref["kind"], "experiences")
                        self.assertEqual([r["id"] for r in ref["content"]], [f"H{i:02}" for i in range(1, 21)])
                    if condition == "given_rules":
                        self.assertEqual(ref["kind"], "rules")
                        for repeated in ("a = ", "Apply the first", "P0 is most urgent", '"factors"'):
                            self.assertNotIn(repeated, ref["content"])

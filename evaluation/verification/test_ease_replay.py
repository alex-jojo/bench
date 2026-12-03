"""Offline tests for the sequential editor and its shared benchmark entry points."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from evaluation.baseline_eval import case_skills
from evaluation.baseline_suites import Suite
from skill_experiments import bool_skills, family_skills
from skill_experiments.ease_replay import checked_votes, extract
from skill_experiments.family_inputs import FamilyInputs
from skill_experiments.model import Generation, IncompleteSkill, Settings
from skill_experiments.pipeline_test_support import offline, response


def vote(verdict, quote):
    return {"verdict": verdict, "quote": quote, "reason": "Fixture verdict from the public observation."}


class History:
    instance = "fixture"
    pyramid_context = "Public task."

    def training(self, instance):
        return [{"id": key} for key in ("A", "B", "C")]

    @staticmethod
    def training_id(row):
        return row["id"]

    def induction_messages(self, instance, ident):
        return [{"role": "user", "content": f"Observed {ident}."}]


class ReplayTest(unittest.TestCase):
    def run_script(self, out, replies):
        class Model:
            settings = Settings()

            def generate(self, messages, budget, metadata):
                phase, expected = replies.pop(0)
                payload = json.loads(messages[-1]["content"])
                if phase != metadata["phase"]:
                    raise AssertionError((phase, metadata))
                if phase.startswith("propose"):
                    result = {"candidates": [{"explanation": s, "skill": s} for s in expected]}
                else:
                    text = payload["trajectory"]
                    result = {key: vote(v, "" if v == "unknown" else text) for key, v in expected.items()}
                return Generation({}, json.dumps(result), "", True, "stop")
        return extract(History(), Model(), out)

    def test_prior_conflict_vetoes_candidate_and_unknown_is_neutral(self):
        script = [("propose/A", ["first", "alternative"]),
                  ("verify/A/A", {"C1": "support", "C2": "support"}),
                  ("propose/B", ["overbroad", "conditional", "unsupported"]),
                  ("verify/B/A", {"C1": "contradict", "C2": "unknown", "C3": "support"}),
                  ("verify/B/B", {"C1": "support", "C2": "support", "C3": "unknown", "current": "contradict"}),
                  ("propose/C", []), ("verify/C/C", {"current": "unknown"})]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            self.assertEqual(self.run_script(out, script), "conditional")
            self.assertFalse(script)
            round2 = json.loads((out / "rounds/02.json").read_bytes())
            self.assertEqual(round2["current_skill"], "first")
            self.assertEqual(round2["eligible"], ["C2"])
            final = json.loads((out / "FROZEN.json").read_bytes())
            self.assertEqual([v["verdict"] for v in final["verdicts"].values()], ["unknown", "support", "unknown"])
            self.assertEqual(final["sha256"], hashlib.sha256((out / "SKILL.md").read_bytes()).hexdigest())

    def test_unresolved_contradiction_cannot_be_published(self):
        script = [("propose/A", ["first"]), ("verify/A/A", {"C1": "support"}),
                  ("propose/B", []), ("verify/B/B", {"current": "contradict"}),
                  ("propose/C", []), ("verify/C/C", {"current": "support"})]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            with self.assertRaises(IncompleteSkill):
                self.run_script(out, script)
            self.assertFalse((out / "SKILL.md").exists())
            self.assertFalse((out / "FROZEN.json").exists())
            self.assertTrue((out / "INCOMPLETE_SKILLS.json").exists())

    def test_verifier_cannot_skip_candidates_or_invent_quotes(self):
        for votes in ({}, {"C1": vote("support", "")}, {"C1": vote("contradict", "invented")}):
            with self.subTest(votes=votes), self.assertRaises(ValueError):
                checked_votes(votes, {"C1": {}}, "Observed A.")

    def test_family_cli_replays_only_the_visible_prefix(self):
        for family, iid in [("boolean", "MX01"), ("multi_select", "PR01"),
                            ("dependency", "W01"), ("state_prediction", "P01")]:
            with self.subTest(family=family), tempfile.TemporaryDirectory() as tmp, offline():
                inputs = FamilyInputs(family, iid)
                public = {r["id"]: inputs.induction_messages(iid, r["id"])[-1]["content"]
                          for r in inputs.training(iid)}
                sequence = []
                seen = []

                def transport(request, metadata):
                    stage, latest, *sources = metadata["phase"].split("/")
                    payload = json.loads(request["messages"][-1]["content"])
                    if stage == "propose":
                        seen.append(latest)
                        result = {"candidates": [{"explanation": "Scoped revision", "skill": f"Revision {latest}"}]}
                    else:
                        source, = sources
                        self.assertIn(source, seen)
                        self.assertEqual(payload["is_new"], source == latest)
                        result = {k: vote("support", public[source][:30]) for k in payload["candidates"]}
                    self.assertEqual(payload["trajectory"], public[payload["trajectory_id"]])
                    sequence.append(metadata["phase"])
                    raw = response(json.dumps(result), request["max_tokens"])
                    raw["local_runtime"] = {"physical_gpu_index": 0, "physical_gpu_uuid": "fixture",
                                            "enable_thinking": True, "effective_top_k": request["top_k"],
                                            "max_output_tokens": request["max_tokens"]}
                    return raw

                out = Path(tmp) / "skill"
                runtime = ({"endpoints": {"extraction": {"gpu_index": 0, "gpu_uuid": "fixture"}}},
                           Settings(), lambda _: 17, transport)
                args = ["family_skills", family, iid, "extract", "--method", "ease_replay",
                        "--config", "fixture", "--out", str(out)]
                with patch.object(sys, "argv", args), patch.object(bool_skills, "extraction_runtime", return_value=runtime):
                    family_skills.main()
                expected = []
                for i, ident in enumerate(public):
                    expected.append(f"propose/{ident}")
                    expected.extend(f"verify/{ident}/{s}" for s in list(public)[:i + 1])
                self.assertEqual(sequence, expected)
                suite = Suite(family, iid)
                skills = case_skills("ease_replay", suite.questions, out / "SKILL.md")
                self.assertEqual(set(skills), set(suite.questions))
                qid = next(iter(skills))
                self.assertIn(skills[qid], suite.opening(qid, "ease_replay", skills[qid], suite.session(qid))[1]["content"])

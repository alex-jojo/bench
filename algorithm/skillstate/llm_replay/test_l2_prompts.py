"""Check L2 message construction on the actual public benchmark contexts."""
import json
import unittest

from skill_experiments.family_inputs import FamilyInputs

from ..python_replay.python_triples import catalog
from . import l2_prompts


class SharedL2Prompt(unittest.TestCase):
    def test_conflicts_are_decided_by_triples(self):
        instruction = " ".join(l2_prompts.SYSTEM.split())
        self.assertIn("check for conflicts among the L1 skills", instruction)
        self.assertIn("set the conflicting claims aside", instruction)
        self.assertIn("directly from the supplied training triples", instruction)
        self.assertIn("Even when all skills agree", instruction)
        self.assertIn("state the uncertainty", instruction)

    def test_public_references_across_the_catalog(self):
        sample = {"buckets": [{"skill": "Always include."}, {"skill": "Always skip."}]}
        for family, instance in sorted(catalog()):
            with self.subTest(family=family, instance=instance):
                native = FamilyInputs(family, instance).pyramid_context
                ref = l2_prompts.reference(family, native)
                system, user = l2_prompts.messages(ref, "Write a rule.", sample)
                self.assertEqual(system, {"role": "system", "content": l2_prompts.SYSTEM})
                self.assertEqual(json.loads(user["content"].rsplit("\n\n", 1)[1]), sample)
                self.assertEqual(user["content"].count(ref), 1)
                if family == "boolean":
                    self.assertNotRegex(ref, r"Read [^.]+ and choose")
                    self.assertIn(native.split("Shared Public Task Structure", 1)[1], ref)
                elif family == "multi_select":
                    self.assertNotIn("### Task", ref)
                    self.assertNotIn("### Completion", ref)
                    self.assertNotIn("Historical initial instructions:", ref)
                    for marker in ("### Fact definitions", "### Available tools", "observation.reward",
                                   "task_success", "at most two" if not instance.startswith("OL") else "one or two"):
                        self.assertIn(marker, ref)
                    if instance.startswith(("OL", "MR")):
                        self.assertIn("Catalog (ID to name)", ref)
                elif family == "dependency":
                    self.assertNotIn("Complete the work order", ref)
                    self.assertEqual(json.loads(ref.split("\n", 1)[1])["tools"], json.loads(native)["tools"])
                    self.assertIn("starting_stock", ref)
                elif family == "state_prediction":
                    self.assertNotIn("Predict the complete track map", ref)
                    self.assertNotIn("Predict the resulting levels", ref)
                    marker = {"Q": "inspection_colors", "R": "inspection_pairs",
                              "P": "tiles", "TK": "comparison_case"}[instance[:-2]]
                    self.assertIn(marker, ref)

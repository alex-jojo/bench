"""Real pinned Trace2Skill code with fake model responses; never opens a network."""
from collections import Counter
import json
from pathlib import Path
import re
import unittest

from .pipeline_test_support import (mail_fixture, pr01_fixture, reference_text, response,
                                    temporary_directory, verified_upstream, offline)
from .model import Settings
from .pipeline_test_support import OfflinePipeline as Pipeline
from .public_rules import skill_rules
from .adapters import MailAdapter, create_adapter, read
from .trace2skill import UpstreamTrace2Skill

class ActualUpstreamChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source, cls.upstream = verified_upstream(cls)
        cls.temp = temporary_directory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.base = Path(cls.temp.name)
        cls.pr01, cls.mail = pr01_fixture(cls.base / "pr01"), mail_fixture(cls.base / "mail")

    def check_environment(self, name, *, root_correction=False):
        adapter = MailAdapter(self.mail) if name == "mail" else create_adapter("pr01_suite", self.pr01)
        instance = adapter.instances()[0]
        by_id = {adapter.training_id(r): r for r in adapter.training(instance)}
        learning_rules = skill_rules(adapter, instance, list(by_id.values()))
        execution_rules = adapter.public_rules(instance)
        phases = Counter()

        def transport(payload, metadata):
            rules = learning_rules if metadata["endpoint"] == "extraction" else execution_rules
            self.assertIn(rules, payload["messages"][0]["content"])
            phase = metadata["phase"]
            phases[phase.split("/", 1)[0]] += 1
            if phase.startswith("analysis/"):
                ident = phase.split("/", 1)[1]
                if adapter.success(by_id[ident]):
                    text = "# Success Memory Item 1\n\n**Observed evidence**\n\n## Description\nOffline fixture.\n\n## Content\nPreserve the supplied profile or email and recorded outcome.\n"
                else:
                    text = "# Failure Cause Items\n\n## Title: Incomplete attempt\n\n## Description\nOffline fixture.\n\n## Content\nOnly recorded actions establish execution.\n\n# Failure Memory Items\n\n## Title\nKeep valid evidence\n\n## Description\nOffline fixture.\n\n## Content\nPreserve valid observations before failure.\n"
            elif metadata["endpoint"] == "extraction":
                edits = [{"file": "SKILL.md", "op": "append_to_section", "target_section": "## Learning objective",
                          "content": "Offline integration: see [observations](references/offline-observations.md)."},
                         {"file": "references/offline-observations.md", "op": "create", "content": "# Offline observations\n\nDeterministic integration fixture; not a learned model rule.\n"}]
                if root_correction and phase == "merge" and phases["merge"] == 5:
                    edits[1]["file"] = "SKILL.md"
                if root_correction and phase == "verification":
                    self.assertIn("blocked edits", payload["messages"][-1]["content"])
                    self.assertEqual(payload["max_tokens"], 16384)
                    edits = edits[1:]
                if phase == "translation":
                    edits = json.loads(re.findall(r"```json\s*\n(.*?)\n```", payload["messages"][1]["content"], re.DOTALL)[-1])
                text = "```json\n" + json.dumps({"reasoning": "offline fixture", "edits": edits,
                                                "changelog_entries": ["offline fixture"]}) + "\n```"
            else:
                text = reference_text(adapter, metadata)
            return response(text, payload["max_tokens"])

        extractor = UpstreamTrace2Skill(self.source)
        run_name = "actual_upstream_" + name + ("_guard" if root_correction else "")
        pipeline = Pipeline(adapter, self.base / run_name, Settings(), lambda m: 17, transport,
                            conditions=["trace2skill"], trace_extractor=extractor)
        # Real pinned parsers and evolver execute; all model responses are mocks.
        with offline():
            result = pipeline.run()[instance]["trace2skill"]
        self.assertEqual(result["status"], "complete")
        self.assertEqual(phases["analysis"], 20)
        self.assertEqual(phases["map"], 20)
        self.assertEqual(phases["merge"], 5)
        self.assertEqual(phases["translation"], 1)
        self.assertEqual(phases["verification"], int(root_correction))
        folder = pipeline.out / "conditions/trace2skill/instances" / instance
        self.assertIn("Deterministic integration fixture", (folder / "SKILL.md").read_text(encoding="utf-8"))
        self.assertTrue((folder / "trace2skill/skill/references/offline-observations.md").is_file())
        self.assertTrue(read(pipeline.out / "AUDIT.json")["passed"])
        from .analysis_reports import POLICY
        reports = folder / "trace2skill/analysis"
        audits = [read(path) for path in reports.glob("*.parse.json")]
        self.assertEqual(len(audits), 20)
        self.assertTrue(all(row["policy"] == POLICY for row in audits))
        errors = sum(not adapter.success(row) for row in by_id.values())
        self.assertEqual(sum(row["mode"] == "grouped_compatible" for row in audits), errors)
        self.assertEqual(sum(row["mode"] == "numbered_success_title_compatible" for row in audits), 20 - errors)
        self.assertEqual(len(list(reports.glob("*.normalized.md"))), len(audits))
        self.assertEqual(read(folder / "trace2skill/ANALYSIS_PARSER_POLICY.json")["policy"], POLICY)
        seen_test = False
        for path in (pipeline.out / "calls").glob("*/request.json"):
            messages = read(path)["messages"]
            if name == "pr01" and messages[1]["content"].startswith("# Procurement desk"):
                _, marker, reference = messages[1]["content"].partition("\n\n### Reference material (skill)\n\n")
                if marker:
                    self.assertIn("Deterministic integration fixture", reference)
                    self.assertNotIn("Deterministic integration fixture", messages[0]["content"])
                    seen_test = True
                continue
            try:
                observation = json.loads(messages[1]["content"])
            except ValueError:
                continue
            if isinstance(observation, dict) and "reference_context" in observation:
                reference = observation["reference_context"]
                self.assertEqual(reference["kind"], "skill")
                self.assertIn("Deterministic integration fixture", reference["content"])
                self.assertNotIn("Deterministic integration fixture", messages[0]["content"])
                seen_test = True
        self.assertTrue(seen_test)

    def test_mixed_mail_upstream_pipeline(self):
        self.check_environment("mail")

    def test_root_correction_is_recorded_and_replayable(self):
        self.check_environment("mail", root_correction=True)

    def test_pr01_mixed_upstream_pipeline(self):
        self.check_environment("pr01")


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Shared reports: real-output regression and ambiguity rejection."""
import hashlib
import json
import re
import unittest

from .analysis_reports import POLICY, parse_analysis_report, parse_error_report
from .pipeline_test_support import optional_directory, parser_module


def block(title="Recorded title", inline=False, optional=""):
    values = [("Title", title), ("Description", "Recorded description"), ("Content", "Recorded evidence\nwith another line.")]
    if optional:
        values.append((optional, "Recorded optional reflection"))
    return "\n\n".join(f"## {key}: {value}" if inline else f"## {key}\n{value}" for key, value in values)


class AnalysisReportChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.upstream = parser_module(cls)

    def parse(self, text):
        return parse_analysis_report(text, False, self.upstream.parse_error_items)

    def test_success_output_remains_exact_upstream_for_every_environment(self):
        text = "Observed evidence\n\n# Success Memory Item 1\n\n" + block()
        result = parse_analysis_report(text, True, self.upstream.parse_success_items)
        self.assertEqual(result.items, self.upstream.parse_success_items(text))
        self.assertEqual(result.audit["mode"], "upstream_success")
        self.assertEqual(result.audit["policy"], POLICY)
        self.assertTrue(result.audit["raw_output_unchanged"])
        self.assertIsNone(result.normalized_text)


    def test_grouped_success_titles_round_trip_across_environments(self):
        raw = ("# Observed Workflow Evidence\nStep 1: acquire the record.\n---\n"
               "# Success Memory Items\n## Title: First  \n## Description  \nObserved D1.\n"
               "## Content\nObserved C1.\nSecond line.\n---\n\n"
               "## Title: Second\n## Description\nObserved D2.\n## Content\nObserved C2.")
        parser = self.upstream.parse_success_items
        self.assertEqual(parse_analysis_report(raw, True, parser, allow_grouped_success=False).items, [])
        for text in (raw, raw.replace("\n", "\r\n"), raw.replace("Workflow Evidence", "Transition Evidence")):
            result = parse_analysis_report(text, True, parser)
            self.assertEqual(result.audit["mode"], "grouped_success_compatible")
            self.assertEqual(result.items, parser(result.normalized_text))
            self.assertEqual([(r["number"], r["title"], r["description"], r["content"]) for r in result.items], [
                (1, "First", "Observed D1.", "Observed C1.\nSecond line."),
                (2, "Second", "Observed D2.", "Observed C2."),
            ])

    def test_supplement_only_an_explicit_standalone_numbered_title(self):
        parser = self.upstream.parse_success_items
        valid = "# Success Memory Item 1\n" + block()
        explicit = "# Success Memory Item 2  \n**Inspect the account**  \n\n## Description\nD\n## Content\nC"
        raw = valid + "\n---\n" + explicit
        result = parse_analysis_report(raw, True, parser)
        self.assertEqual(result.audit["mode"], "numbered_success_title_compatible")
        self.assertEqual(result.items, [parser(valid)[0], {**parser(explicit)[0], "title": "**Inspect the account**"}])
        self.assertEqual(result.normalized_text, raw.replace("**Inspect", "## Title\n**Inspect"))
        self.assertEqual(result.audit["source_sha256"], hashlib.sha256(raw.encode()).hexdigest())
        for bad in (raw.replace("**Inspect the account**", "## Title"),
                    raw.replace("**Inspect the account**", "no marked title"),
                    raw.replace("**Inspect the account**", "**One**\n**Two**"),
                    raw.replace("## Description\nD\n", "## Description\n\n"),
                    raw + "\n## Description\nDuplicate"):
            with self.subTest(bad=bad):
                rejected = parse_analysis_report(bad, True, parser)
                self.assertEqual(rejected.items, [])
                self.assertEqual(rejected.audit["mode"], "rejected")
                self.assertIsNone(rejected.normalized_text)

    def test_br01_success_fallback_preserves_numbered_and_rejects_partial_reports(self):
        parser = self.upstream.parse_success_items
        valid = "# Success Memory Item 1\n" + block()
        result = parse_analysis_report(valid, True, parser, allow_grouped_success=True)
        self.assertEqual(result.items, parser(valid))
        self.assertIsNone(result.normalized_text)

        group = "# Success Memory Items\n## Title: Example\n## Description\nD\n## Content\nC"
        variants = (group + "\n## Title: unfinished", group.replace("## Description", "## Other"),
                    group.replace("\nD\n", "\n\n"), group + "\n" + group,
                    group.replace("Example\n", "Example\nextra title text\n"))
        for text in variants:
            with self.subTest(text=text):
                result = parse_analysis_report(text, True, parser, allow_grouped_success=True)
                self.assertEqual(result.items, [])
                self.assertIsNone(result.normalized_text)

    def test_numbered_items_are_returned_exactly_as_upstream(self):
        text = "# Failure Memory Item 7\n\n" + block()
        result = self.parse(text)
        self.assertEqual(result.items, self.upstream.parse_error_items(text))
        self.assertEqual(result.audit["mode"], "upstream_numbered")
        self.assertIsNone(result.normalized_text)

    def test_grouped_items_keep_types_fields_and_per_type_numbers(self):
        text = "# Failure Cause Items\n" + block("Cause") + "\n# Failure Memory Items\n" + block("First") + "\n" + block("Second")
        result = self.parse(text)
        self.assertEqual([x["type"] for x in result.items], ["failure_cause", "failure_memory", "failure_memory"])
        self.assertEqual([x["number"] for x in result.items], [1, 1, 2])
        self.assertEqual([x["title"] for x in result.items], ["Cause", "First", "Second"])
        self.assertEqual(self.upstream.parse_error_items(result.normalized_text), result.items)
        for item in result.items:
            self.assertIn(item["content"], text)

    def test_inline_fields_outer_fence_crlf_and_optional_sections(self):
        body = "# Failure Cause Items\n" + block(inline=True, optional="Relation to Skill")
        body += "\n# Failure Memory Items\n" + block(inline=True, optional="Skill Reflection")
        for text in [body, body.replace("\n", "\r\n"), "```markdown\n" + body + "\n```"]:
            with self.subTest(format=text[:20]):
                result = self.parse(text)
                self.assertEqual(len(result.items), 2, result.audit)
                self.assertEqual(result.audit["inline_fields_normalized"], 8)
                self.assertEqual(result.items[0]["relation_to_skill"], "Recorded optional reflection")
                self.assertEqual(result.items[1]["skill_reflection"], "Recorded optional reflection")

    def test_incomplete_duplicate_and_misordered_fields_are_not_repaired(self):
        good = "# Failure Memory Items\n" + block()
        variants = [good.replace("## Content", "## Unknown"),
                    good.replace("Recorded description", ""),
                    good.replace("## Content", "## Description\nExtra\n## Content"),
                    good.replace("## Title", "## Content", 1),
                    good + "\n## Title\nIncomplete final item",
                    "# Failure Memory Items\n## Description\nNo Title\n" + block(),
                    "# Failure Cause Items\n# Failure Memory Items\n" + block()]
        for text in variants:
            with self.subTest(text=text):
                self.assertEqual(self.parse(text).items, [])

    def test_mixed_duplicate_groups_preambles_and_nested_examples_are_rejected(self):
        good = "# Failure Memory Items\n" + block()
        variants = [good + "\n# Failure Memory Item 2\n" + block(),
                    good + "\n" + good,
                    "Unassigned preamble\n" + good,
                    good + "\n## Unexpected section\nExtra text",
                    good + "\n```markdown\n# Failure Memory Items\n" + block() + "\n```"]
        for text in variants:
            with self.subTest(text=text):
                self.assertEqual(self.parse(text).items, [])

    def test_real_saved_reports_and_raw_field_integrity(self):
        base = optional_directory(self, "PIPELINE_REAL_REPORTS")
        counts = {"upstream_numbered": 0, "grouped_compatible": 0}
        success_count = 0
        for row in json.loads((base / "records.json").read_bytes()):
            path = base / row["path"]
            before = path.read_bytes()
            self.assertEqual(hashlib.sha256(before).hexdigest(), row["final_sha256"])
            text = before.decode("utf-8")
            if row["kind"] == "success":
                success_count += 1
                self.assertTrue(self.upstream.parse_success_items(text))
                continue
            result = self.parse(text)
            self.assertEqual(len(result.items), 6, (row["instance"], result.audit))
            counts[result.audit["mode"]] += 1
            for item in result.items:
                for field in ["title", "description", "content"]:
                    self.assertIn(item[field], text)
            self.assertEqual(path.read_bytes(), before)
            # Removing the last Content directly from each real source must
            # reject the whole report, keeping its original heading style.
            content_headers = list(re.finditer(r"^##[ \t]+Content(?:[ \t]*:.*)?[ \t]*\r?$", text, re.MULTILINE))
            self.assertTrue(content_headers)
            truncated = text[:content_headers[-1].start()]
            self.assertEqual(self.parse(truncated).items, [])
        self.assertEqual(success_count, 120)
        self.assertEqual(counts, {"upstream_numbered": 3, "grouped_compatible": 12})

    def test_real_pr01_reports_recover_r18_without_changing_other_reports(self):
        root = optional_directory(self, "PIPELINE_PR01_REPORTS")
        records = {r["id"]: r for r in [json.loads(s) for s in
            (root / "storage/datasets/public/training/trajectories.jsonl").read_bytes().splitlines()]}
        folder = root / "results/conditions/trace2skill/instances/PR01/trace2skill/analysis"
        counts = {"unchanged": 0, "recovered": 0}
        for path in sorted(folder.glob("R*.md")):
            before = path.read_bytes()
            text = before.decode("utf-8")
            success = records[path.stem]["outcome"]["task_success"]
            parser = self.upstream.parse_success_items if success else self.upstream.parse_error_items
            original = parser(text)
            result = parse_analysis_report(text, success, parser)
            self.assertTrue(result.items, (path.name, result.audit))
            if path.stem == "R18":
                self.assertEqual(original, [])
                self.assertEqual(len(result.items), 6)
                self.assertEqual(result.audit["mode"], "grouped_compatible")
                for item in result.items:
                    for key in ["title", "description", "content"]:
                        self.assertIn(item[key], text)
                last_content = list(re.finditer(r"^## Content\s*$", text, re.MULTILINE))[-1]
                self.assertEqual(self.parse(text[:last_content.start()]).items, [])
                counts["recovered"] += 1
            else:
                self.assertEqual(result.items, original, path.name)
                self.assertIsNone(result.normalized_text)
                counts["unchanged"] += 1
            self.assertEqual(path.read_bytes(), before)
        self.assertEqual(counts, {"unchanged": 17, "recovered": 1})


if __name__ == "__main__":
    unittest.main(verbosity=2)

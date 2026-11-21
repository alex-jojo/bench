"""Check new and historical selection results through the evaluation runner."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from experiment import Env, Generation, PROTOCOL, save
from multi_select import required_ids
from progress import collect


class ReportingTests(unittest.TestCase):
    def test_new_and_historical_results_share_one_summary(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch("experiment.ROOT", root), patch("progress.ROOT", root):
                env = Env("GB01")
                model = Mock()
                model.generate.return_value = Generation({}, '{"selected":["a"]}', "", True, "stop")
                result = env.play("direct", {"id": "Q01"}, "", model)
                self.assertEqual((result["exact"], result["partial_score"]), (False, 0.5))
                model.generate.return_value = Generation({}, '{"selected":["a","b"]}', "", True, "length")
                result = env.play("direct", {"id": "Q02"}, "", model)
                self.assertEqual((result["exact"], result["partial_score"]), (False, 0.0))

                previous = dict(instance="GB02", case="Q01", method="direct", protocol=PROTOCOL,
                                selected=None, format_error="Incomplete model response", exact=False, calls=1)
                save(root / "results/GB02/direct/cases/Q01/RESULT.json", previous)
                # Older runs could defer grading a valid letter selection to the author host.
                previous.update(instance="OL01", selected=sorted(required_ids("OL01", "Q01")),
                                format_error=None, exact=None)
                save(root / "results/OL01/direct/cases/Q01/RESULT.json", previous)

                report = collect()
                summary = {row["family"]: row for row in report["summary"]}
                self.assertEqual(summary["All"], dict(method="direct", family="All", completed=4,
                                                      exact_accuracy=0.25, mean_partial_score=0.375))
                self.assertEqual(summary["GB"]["mean_partial_score"], 0.5 / 3)
                self.assertEqual(summary["OL"]["exact_accuracy"], 1.0)
                self.assertEqual(len(report["rows"]), 4)

                # A cache hit with a matching prompt can also return an older result.
                path = env.base / "direct/cases/Q01/RESULT.json"
                cached = json.loads(path.read_bytes())
                del cached["partial_score"]
                save(path, cached)
                self.assertEqual(env.play("direct", {"id": "Q01"}, "", model)["partial_score"], 0.5)
                self.assertEqual(model.generate.call_count, 2)

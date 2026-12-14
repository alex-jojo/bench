"""Offline checks for the shared L1 request limit, ordered feedback and resume."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event, Lock, get_ident
import unittest

from . import l1_prediction, synthesize_event_l2 as cli
from .test_l1_cross import answer
from .test_replay import Model
from .test_selection_policy import archive, gb_cases, pack


class RecordConcurrency(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_one_card_parallelizes_both_phases_and_preserves_input_order(self):
        def bucket(bid, reward):
            evidence = [dict(case=f"C{reward}{n}", action_id="step/1", condition={"state": {"n": n}},
                             feedback={"reward": reward}) for n in range(4)]
            return dict(id=bid, event=pack(reward)["action"], evidence=evidence)

        def run(path, reply, pool=None):
            return l1_prediction.predict_card(
                "Context", "GB01", bucket("GB01-001", 0), "Draft", path,
                lambda _: Model(reply), 1, l1_prediction.profile("multi_select", "GB01"),
                siblings=[bucket("GB01-002", 1)], request_pool=pool)

        def scripted(data, meta):
            if meta["phase"] == "l1_predict":
                return {"prediction": 0}
            if meta["phase"] == "l1_cross_review":
                return answer("no_counterexample" if meta["round"] else "counterexample")
            self.assertEqual([x["state"]["state"]["n"] for x in data["cross_feedback"]], list(range(4)))
            return {"skill": "Revised"}

        expected = run(self.root / "serial", scripted)
        lock = Lock()
        gates = {p: Event() for p in ("l1_predict", "l1_cross_review")}
        reached = Counter()

        def concurrent(data, meta):
            phase = meta["phase"]
            if not meta["round"] and phase in gates:
                with lock:
                    reached[phase] += 1
                    if reached[phase] == 4:
                        gates[phase].set()
                self.assertTrue(gates[phase].wait(5))
            return scripted(data, meta)

        with ThreadPoolExecutor(4) as pool:
            actual = run(self.root / "parallel", concurrent, pool)
            self.assertEqual(reached, {"l1_predict": 4, "l1_cross_review": 4})
            self.assertEqual(actual, expected)
            self.assertEqual(run(self.root / "serial", self.fail, pool), expected)
        for file in (self.root / "parallel").rglob("*.json"):
            original = self.root / "serial" / file.relative_to(self.root / "parallel")
            self.assertEqual(file.read_bytes(), original.read_bytes())

    def test_cards_and_rewrites_share_one_budget(self):
        histories = gb_cases()
        for n in range(2, 9):
            histories["F"][f"step/{n}"] = pack(0)
        inputs, args = archive(self.root, "GB01", histories)
        args.l1_check, args.verify_l1, args.l1_rewrites = "predict_cross", "only", 1
        args.workers = 4
        threads, phases = set(), set()
        lock, ready = Lock(), Event()

        def reply(data, meta):
            with lock:
                threads.add(get_ident())
                phases.add(meta["phase"])
                if len(threads) >= args.workers:
                    ready.set()
            self.assertTrue(ready.wait(5))
            if meta["phase"] == "l1_predict":
                return {"prediction": int(data["state"]["opening"]["initial"]["order"]["birthday"])}
            if meta["phase"] == "l1_cross_review":
                return answer("no_counterexample" if meta["round"] else "counterexample")
            return {"skill": "Revised"}

        result = cli.run_instance(inputs, "GB01", args, lambda _: Model(reply))
        self.assertEqual(phases, {"l1_predict", "l1_cross_review", "l1_predict_rewrite"})
        self.assertEqual(len(threads), args.workers)
        self.assertEqual(result["passed"], 2)
        args.workers = 1
        self.assertEqual(cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail)), result)

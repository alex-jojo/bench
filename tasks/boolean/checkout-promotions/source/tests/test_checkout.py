from collections import Counter, defaultdict
import json
import unittest

from order_checkout_env import OrderEnvironment, classify_order, list_instances, order_bits
from order_checkout_env.environment import DATA_DIR as DATA, public_submission
from skill_experiments.bool_protocol import skill_outcome


LABELS = ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
STORES = [f"OD{i:02}" for i in range(1, 13)]


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


class CheckoutTests(unittest.TestCase):
    def test_dataset_and_coverage(self):
        self.assertEqual(list(list_instances()), STORES)
        across_stores = defaultdict(Counter)
        for store in STORES:
            with self.subTest(store=store):
                folder = DATA / "instances" / store
                tests = load_rows(folder / "public" / "test12.jsonl")
                history = load_rows(folder / "public" / "training20.jsonl")
                policy = load_json(folder / "author" / "policy.json")
                answers = load_json(folder / "author" / "answer_key.json")["answers"]
                key = {r["id"]: r for r in answers}
                self.assertEqual(len(answers), 12)
                self.assertEqual(len(tests), 12)
                self.assertEqual({r["id"] for r in tests}, set(key))
                self.assertEqual(len(key), 12)
                self.assertEqual(len(history), 20)
                self.assertEqual(len({r["id"] for r in history}), 20)
                train_bits = {order_bits(r["initial_observation"]["order"]) for r in history}
                self.assertEqual(len(train_bits), 20)
                self.assertEqual(Counter(map(skill_outcome, history)), {True: 10, False: 10})
                for r in history:
                    initial = r["initial_observation"]
                    step, = r["steps"]
                    self.assertEqual(initial["options"], LABELS)
                    self.assertIs(skill_outcome(r), step["action"]["label"] == classify_order(initial["order"], policy))

                seen = {}
                conflicts = set()
                for q in tests:
                    case = q["id"]
                    self.assertEqual(set(q), {"id", "task", "order", "options"})
                    self.assertEqual(q["options"], LABELS)
                    bits = order_bits(q["order"])
                    label = key[case]["correct_label"]
                    self.assertEqual(bits, key[case]["bits"])
                    self.assertEqual(classify_order(q["order"], policy), label)
                    self.assertNotIn(bits, train_bits)
                    self.assertNotIn(bits, seen)
                    seen[bits] = label
                    across_stores[json.dumps(q["order"], sort_keys=True)][label] += 1
                    active = {c for c, bit in zip("abcdef", bits) if bit == "1"}
                    matches = [idx for idx, rule in enumerate(policy["rules"])
                               if any(set(term) <= active for term in rule["condition"].split("|"))]
                    expected = policy["rules"][matches[0]]["label"] if matches else policy["default"]
                    self.assertEqual(expected, label)
                    conflicts.update((matches[0], other) for other in matches[1:])

                self.assertEqual(Counter(seen.values()), dict.fromkeys(LABELS, 3))
                self.assertEqual(conflicts, {(0, 1), (0, 2), (1, 2)})
                flips = {int(x, 2) ^ int(y, 2) for x in seen for y in seen if seen[x] != seen[y]}
                self.assertGreaterEqual(len(flips & {1, 2, 4, 8, 16, 32}), 2)
        self.assertEqual(len(across_stores), 36)
        self.assertTrue(all(counts == dict.fromkeys(LABELS, 1) for counts in across_stores.values()))
        self.assertEqual(sum(max(counts.values()) for counts in across_stores.values()), 36)

    def test_isolated_model_inputs_and_grading(self):
        factors = load_json(DATA / "suite.json")["factors"]
        for store in STORES:
            folder = DATA / "instances" / store
            policy = load_json(folder / "author" / "policy.json")
            history = [
                public_submission(r, LABELS)
                for r in load_rows(folder / "public" / "training20.jsonl")
            ]
            for q in load_rows(folder / "public" / "test12.jsonl"):
                label = classify_order(q["order"], policy)
                visible = {k: q[k] for k in ("task", "order", "options")}
                for condition in ("direct", "direct20", "given_rules"):
                    with self.subTest(store=store, case=q["id"], condition=condition):
                        env = OrderEnvironment(store, q["id"], condition)
                        observation = env.observation()
                        if condition == "direct20":
                            self.assertEqual(observation.pop("history"), history)
                            self.assertIsInstance(observation.pop("history_instructions"), str)
                        elif condition == "given_rules":
                            rules = observation.pop("rules")
                            self.assertIsInstance(rules.pop("instructions"), str)
                            self.assertEqual(rules, {"factors": factors, **policy})
                        self.assertEqual(observation, visible)
                        self.assertEqual(env.submit(label), {
                            "label_correct": True, "task_success": True, "terminal": True,
                        })

    def test_wrong_and_invalid_submissions_end_attempt(self):
        env = OrderEnvironment("OD01", "Q01")
        self.assertEqual(env.submit("No promotion"), {
            "label_correct": False, "task_success": False, "terminal": True,
        })
        with self.assertRaises(RuntimeError):
            env.submit("CNY 20 off")
        other = OrderEnvironment("OD01", "Q01")
        with self.assertRaises(ValueError):
            other.submit("unknown")
        with self.assertRaises(RuntimeError):
            other.submit("CNY 20 off")

    def test_inclusive_subtotal_and_weekend_boundaries(self):
        order = OrderEnvironment("OD01", "Q01").observation()["order"]
        order["merchandise_subtotal_cny_before_discounts_excluding_shipping"] = 199.99
        order["order_day"] = "Friday"
        self.assertEqual(order_bits(order)[3::2], "00")
        order["merchandise_subtotal_cny_before_discounts_excluding_shipping"] = 200
        order["order_day"] = "Sunday"
        self.assertEqual(order_bits(order)[3::2], "11")


if __name__ == "__main__":
    unittest.main()

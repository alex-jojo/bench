"""Build checkout histories by replaying authored actions in the deployed OrderEnvironment."""
import argparse
import hashlib
import json
import shutil
from itertools import combinations, permutations
from pathlib import Path
from tempfile import TemporaryDirectory

from order_checkout_env.environment import DATA_DIR, OrderEnvironment, order_bits


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_rows(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"".join((json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
                              for row in records))


def rule_shapes():
    factors = "abcdef"
    terms = []
    for size in (1, 2, 3):
        for group in combinations(factors, size):
            mask = sum(1 << (5 - factors.index(x)) for x in group)
            for op in (["and"] if size == 1 else ["and", "or"]):
                name = ("" if op == "and" else "|").join(group)
                hits = tuple((x & mask == mask) if op == "and" else bool(x & mask) for x in range(64))
                terms.append((mask, name, hits))
    shapes = []
    for a in terms:
        for b in terms:
            if a[0] & b[0]:
                continue
            for c in terms:
                if c[0] != (63 ^ (a[0] | b[0])):
                    continue
                branch = tuple(0 if a[2][x] else 1 if b[2][x] else 2 if c[2][x] else 3 for x in range(64))
                shapes.append(((a[1], b[1], c[1]), branch))
    return shapes


def certify(traces, policy, labels, shapes):
    evidence = []
    for t in traces:
        step = t["steps"][0]
        order = int(order_bits(t["initial_observation"]["order"]), 2)
        label = step["action"]["arguments"]["label"]
        evidence.append((order, labels.index(label), step["observation"]["label_correct"]))
    maps = list(permutations(range(4)))
    candidates = [(i, m) for i in range(len(shapes)) for m in maps]
    assert len(candidates) == 51840
    counts = []
    for order, label, correct in evidence:
        candidates = [(i, m) for i, m in candidates if (m[shapes[i][1][order]] == label) == correct]
        counts.append(len(candidates))
    assert len(candidates) == 1
    i, m = candidates[0]
    assert shapes[i][0] == tuple(r["condition"] for r in policy["rules"])
    assert [labels[k] for k in m] == [r["label"] for r in policy["rules"]] + [policy["default"]]
    return counts


def build(out, scratch, reference_run):
    suite = read(DATA_DIR / "suite.json")
    labels = suite["labels"]
    shapes = rule_shapes()
    real = reference_run / "episodes/OD01/Q01"
    request = read(real / "calls/000001/request.json")
    final = (real / "calls/000001/final.txt").read_text().strip()
    predicted = read(real / "score.json")["predicted"]
    if final != predicted:
        from skill_experiments.bool_protocol import parse_label
        assert parse_label(final, labels) == predicted
    mail_path = DATA_DIR.resolve().parent / "mail/instances/MX01/training20/trajectories.jsonl"
    mail_sample = rows(mail_path)[0]
    source = mail_sample["source"]
    write(scratch / "suite.json", suite)
    manifest = {"source": source, "synthetic": True, "model_calls": 0,
                "order_schema_reference": str(real), "language": "English",
                "mail_schema_reference": "email_classification_env/data/instances/MX01/training20/trajectories.jsonl",
                "data_version": suite["version"], "stores": {}}
    for store in suite["instances"]:
        folder = DATA_DIR / "instances" / store
        history = rows(folder / "public/training20.jsonl")
        tests = rows(folder / "public/test12.jsonl")
        assert [r["id"] for r in history] == [f"H{n:02}" for n in range(1, 21)]
        bits = {order_bits(r["order"]) for r in history}
        assert len(bits) == 20 and bits.isdisjoint(order_bits(t["order"]) for t in tests)
        # Give the real one-shot session the H cases in a temporary dataset.
        staged = scratch / "instances" / store
        (staged / "author").mkdir(parents=True)
        shutil.copyfile(folder / "author/policy.json", staged / "author/policy.json")
        public = OrderEnvironment(store, tests[0]["id"]).observation()
        write_rows(staged / "public/test12.jsonl", [dict(public, id=h["id"], order=h["order"]) for h in history])
        traces = []
        flat = []
        for h in history:
            hid = h["id"]
            episode = OrderEnvironment(store, hid, data_dir=scratch)
            messages = episode.messages()
            obs = episode.observation()
            payload = messages[-1]["content"].split("6. Initial Observation\n")[-1]
            assert set(obs) == {"order", "task", "options"} and json.loads(payload) == obs
            label = h["submitted"]
            feedback = episode.submit(label)
            assert feedback == {"label_correct": h["label_correct"], "task_success": h["label_correct"], "terminal": True}
            step = {"step": 1,
                    "action": {"name": "submit", "arguments": {"label": label}}, "observation": feedback}
            trace = {"id": hid, "source": source, "synthetic": True, "is_real_model_rollout": False,
                     "model_calls": 0, "contains_native_thinking": False, "initial_observation": obs,
                     "steps": [step], "task_success": feedback["task_success"]}
            assert trace.keys() == mail_sample.keys() and step.keys() == mail_sample["steps"][0].keys()
            traces.append(trace)
            flat.append({"order": obs["order"], "submitted": label, "label_correct": feedback["label_correct"]})
            dest = out / "episodes" / store / hid
            call = dest / "calls/000001"
            write(call / "request.json", dict(request, messages=messages))
            final = json.dumps({"label": label}) if episode.balanced else label
            (call / "final.txt").write_text(final, encoding="utf-8")
            write(dest / "score.json", {"instance": store, "case": hid, "condition": "direct",
                                        "predicted": label, "correct": feedback["task_success"], "error": None,
                                        "synthetic": True, "is_real_model_rollout": False, "model_calls": 0})
        for test in tests:
            direct20 = OrderEnvironment(store, test["id"], "direct20").observation()
            assert direct20["history"] == flat
        assert sum(t["task_success"] for t in traces) == 10
        dest = out / "instances" / store / "training20"
        path = dest / "trajectories.jsonl"
        write_rows(path, traces)
        serialized = rows(path)
        counts = certify(serialized, read(folder / "author/policy.json"), labels, shapes)
        write(dest / "LABEL_CONTRACT.json", {"schema": "checkout_correctness_only_synthetic_v1",
              "trajectory_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "successes": 10, "failures": 10,
              "public_feedback_version": "checkout_correctness_only_v1", "source": "verified_synthetic_CPU_action_replay"})
        manifest["stores"][store] = {"surviving_candidates_after_each_history": counts}
    write(out / "manifest.json", manifest)
    (out / "README.md").write_text(
        "# Checkout training trajectories\n\n"
        "Each store has 20 separate one-step episodes with authored submissions and feedback returned by "
        "OrderEnvironment.submit. Ten submissions succeed and ten fail. Each store's history uniquely identifies "
        "its author policy among 51,840 ordered policies. All six variables occur once, each condition has one "
        "to three variables and is a pure AND or OR, and all four output permutations are considered.\n\n"
        "Read instances/ODxx/training20/trajectories.jsonl for training. "
        "The action names the checkout API method and its exact label argument. A failed episode discloses only "
        "that the selected option was wrong. Projecting order, label, and label_correct gives precisely the "
        "current direct20 input. Each store has a separate file.\n\n"
        "episodes/ODxx/Hxx reproduces the order runner's request, final answer and score layout. "
        "request.json is the unsent input using the reference run's generation settings and the current "
        "English environment messages. final.txt is an authored selection replayed on CPU. "
        "manifest.json records validation and reference paths.\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--reference-run", type=Path, required=True)
    args = parser.parse_args()
    target = args.out.resolve()
    if target.exists():
        parser.error(f"output exists: {target}")
    with TemporaryDirectory(dir=target.parent) as tmp:
        work = Path(tmp)
        build(work / "dataset", work / "replay", args.reference_run)
        (work / "dataset").rename(target)

"""Validate the frozen suites offline using the workspace environment implementations."""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]))
from email_classification_env.build_mixed_mail_core12 import features, read_policy
from email_classification_env.dataset import MailDataset
from email_classification_env.policy import LABELS as PRIORITIES, classify
from email_classification_env.session import OneStepEmailEnvironment
from order_checkout_env import OrderEnvironment, classify_order, order_bits
from order_checkout_env.environment import LABELS as PROMOTIONS


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def mail_bits(q):
    facts = features(q)
    return "".join(str(facts[k]) for k in "abcdef")


def branch_masks(mail):
    """Enumerate the disjoint branch truth sets for each allowed ordered rule shape."""
    universe = (1 << 64) - 1
    atoms = {k: sum(1 << x for x in range(64) if x & k) for k in [1, 2, 4, 8, 16, 32]}
    terms = []
    for size in (1, 2, 3):
        for group in combinations(atoms, size):
            mask = sum(group)
            terms.append((mask, sum(1 << x for x in range(64) if x & mask == mask)))
            if size > 1:
                terms.append((mask, sum(1 << x for x in range(64) if x & mask)))
            if mail and size == 3:
                for single in group:
                    left, right = (v for v in group if v != single)
                    terms.append((mask, atoms[single] | (atoms[left] & atoms[right])))
    for am, a in terms:
        for bm, b in terms:
            if am & bm:
                continue
            for cm, c in terms:
                if am | bm | cm == 63 and not (am | bm) & cm:
                    yield (a, b & ~a, c & ~(a | b), universe & ~(a | b | c))


def history_candidates(shapes, labels, history):
    positive = dict.fromkeys(labels, 0)
    negative = dict.fromkeys(labels, 0)
    for bits, label, correct in history:
        evidence = positive if correct else negative
        evidence[label] |= 1 << int(bits, 2)
    count = 0
    for branches in shapes:
        allowed = [[label for label in labels if not (positive[label] & ~branch or negative[label] & branch)]
                   for branch in branches]
        if all(allowed):
            count += sum(all(v in choices for v, choices in zip(p, allowed)) for p in permutations(labels))
    return count


def verify(kind, scratch):
    mail = kind == "mail"
    labels = PRIORITIES if mail else PROMOTIONS
    shapes = list(branch_masks(mail))
    root = ROOT / kind
    meta = read(root / ("SUITE.json" if mail else "suite.json"))
    instances = meta["instances"]
    assert instances == [f"{'MX' if mail else 'OD'}{i:02}" for i in range(1, 13)]
    groups, profiles, public_questions = defaultdict(dict), {}, {}
    reports = {}
    for org in instances:
        folder = root / "instances" / org
        policy = read(folder / "author/policy.json")
        if mail:
            dataset = MailDataset(root, instance=org)
            assert read_policy(folder / "author/policy.md") == policy == dataset.policy()
            questions, expected = dataset.questions(), dataset.expected()
            hist_path = folder / "training20/trajectories.jsonl"
            contract = read(hist_path.with_name("LABEL_CONTRACT.json"))
            assert contract["trajectory_sha256"] == hashlib.sha256(hist_path.read_bytes()).hexdigest()
        else:
            questions = rows(folder / "public/test12.jsonl")
            keys = read(folder / "author/answer_key.json")["answers"]
            expected = {k["id"]: k["correct_label"] for k in keys}
            assert len(keys) == 12
            hist_path = folder / "public/training20.jsonl"
        history = rows(hist_path)
        if mail:
            assert all("thought" not in step for row in history for step in row["steps"])
        if not mail:
            trace_path = folder / "training20/trajectories.jsonl"
            receipt = read(trace_path.with_name("LABEL_CONTRACT.json"))
            assert receipt["trajectory_sha256"] == hashlib.sha256(trace_path.read_bytes()).hexdigest()
            traces = rows(trace_path)
            assert len(traces) == len(history)
            for trace, h in zip(traces, history):
                step, = trace["steps"]
                assert "thought" not in step
                assert trace["id"] == h["id"] and trace["initial_observation"] == {
                    "task": questions[0]["task"], "options": questions[0]["options"], "order": h["order"]}
                assert step["action"] == {"name": "submit", "arguments": {"label": h["submitted"]}}
                assert step["observation"] == {"label_correct": h["label_correct"], "task_success": h["label_correct"], "terminal": True}
                assert trace["task_success"] is h["label_correct"]
        assert len(questions) == len(expected) == 12 and {q["id"] for q in questions} == expected.keys()
        assert len(history) == len({r["id"] for r in history}) == 20
        # Replay the historical actions in a separate episode view using the native grader.
        if mail:
            stage = scratch / org
            (stage / "public").mkdir(parents=True)
            (stage / "author").mkdir()
            (stage / "public/questions.jsonl").write_text("".join(json.dumps(
                {"id": h["id"], "initial_observation": h["initial_observation"]})+"\n" for h in history), encoding="utf-8")
            gold = [{"id": h["id"], "correct_label": classify(features(h), policy)} for h in history]
            (stage / "author/answer_key.json").write_text(json.dumps({"answers": gold}), encoding="utf-8")
        else:
            stage = scratch / "checkout"
            sf = stage / "instances" / org
            (sf / "public").mkdir(parents=True)
            (sf / "author").mkdir()
            (stage / "suite.json").write_bytes((root / "suite.json").read_bytes())
            (sf / "author/policy.json").write_bytes((folder / "author/policy.json").read_bytes())
            (sf / "public/test12.jsonl").write_text("".join(json.dumps(
                {**questions[0], "id": h["id"], "order": h["order"]})+"\n" for h in history), encoding="utf-8")
        evidence = []
        for h in history:
            if mail:
                step, = h["steps"]
                act = step["action"]
                episode = OneStepEmailEnvironment(stage, case=h["id"])
                assert episode.observation() == h["initial_observation"]
                feedback = episode.call(act["name"], act["arguments"])
                assert feedback == step["observation"] and h["task_success"] is feedback["label_correct"]
                evidence.append((mail_bits(h), act["arguments"]["priority"], h["task_success"]))
            else:
                episode = OrderEnvironment(org, h["id"], data_dir=stage)
                assert episode.submit(h["submitted"])["label_correct"] is h["label_correct"]
                evidence.append((order_bits(h["order"]), h["submitted"], h["label_correct"]))
        assert Counter(ok for _, _, ok in evidence) == {True: 10, False: 10}
        assert len({bits for bits, _, _ in evidence}) == 20
        assert history_candidates(shapes, labels, evidence) == 1
        seen = {}
        precedence = set()
        for q in questions:
            qid = q["id"]
            gold = expected[qid]
            if mail:
                bits = mail_bits(q)
                assert gold == classify(features(q), policy)
                for label in labels:
                    episode = OneStepEmailEnvironment(root, instance=org, case=qid)
                    assert episode.observation() == q["initial_observation"]
                    assert episode.call("submit_priority", {"email_id": qid, "priority": label})["label_correct"] is (label == gold)
            else:
                bits = order_bits(q["order"])
                assert bits == next(k["bits"] for k in keys if k["id"] == qid)
                assert q["options"] == list(labels) and gold == classify_order(q["order"], policy)
                for label in labels:
                    episode = OrderEnvironment(org, qid, data_dir=root)
                    assert episode.observation() == {k: q[k] for k in ("task", "order", "options")}
                    assert episode.submit(label)["label_correct"] is (label == gold)
                direct20 = OrderEnvironment(org, qid, "direct20", data_dir=root).observation()
                assert direct20["history"] == [{k: h[k] for k in ("order", "submitted", "label_correct")} for h in history]
            assert bits not in seen and org not in groups[qid]
            assert public_questions.setdefault(qid, q) == q and profiles.setdefault(bits, qid) == qid
            seen[bits] = gold
            groups[qid][org] = gold
            active = {k for k, v in zip("abcdef", bits) if v == "1"}
            hits = [j for j, rule in enumerate(policy["rules"]) if any(set(term) <= active for term in
                    (rule["any_of"] if mail else rule["condition"].split("|")))]
            if hits:
                precedence.update((hits[0], j) for j in hits[1:])
        assert seen.keys().isdisjoint(b for b, _, _ in evidence)
        assert Counter(seen.values()) == dict.fromkeys(labels, 3)
        flips = {int(x, 2) ^ int(y, 2) for x in seen for y in seen if seen[x] != seen[y]}
        changed = sorted("abcdef"[5-i] for i in range(6) if 1 << i in flips)
        assert len(changed) >= 2 and precedence == {(0,1), (0,2), (1,2)}
        reports[org] = {"test_labels": dict(Counter(seen.values())), "single_fact_flips": changed,
                        "history_candidates_remaining": 1}
    assert len(profiles) == len(groups) == 36
    answer_book = (root / "author/Answers.md").read_text(encoding="utf-8")
    for qid, orgs in groups.items():
        assert len(orgs) == 4 and set(orgs.values()) == set(labels)
        inverse = {label: org for org, label in orgs.items()}
        assert "| " + " | ".join([qid] + [inverse[l] for l in labels]) + " |" in answer_book
    for path in root.rglob("*"):
        if path.is_file():
            assert not any("\u3400" <= c <= "\u9fff" for c in path.read_text(encoding="utf-8")), path
    return {"version": meta["version"], "instances": len(instances), "test_cases": 144,
            "distinct_inputs": 36, "organizations_per_input": 4, "best_content_only_correct": 36,
            "replayed_training_cases": 240, "candidate_policies_per_instance": len(shapes)*24, "per_instance": reports}


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        print(json.dumps({kind: verify(kind, Path(temp)) for kind in ("mail", "order")}, indent=2))

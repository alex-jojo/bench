"""Replay the raw model responses and verify prompts, settings and scores."""
import hashlib
import json
from pathlib import Path

from skill_experiments.model import split_response
from .core import Episode, messages
from .fixtures import CASES
from .run import SETTINGS


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def audit(out):
    out = Path(out)
    meta = load(out / "run.json")
    assert meta["settings"] == SETTINGS
    for name, digest in meta["source_sha256"].items():
        assert hashlib.sha256((Path(__file__).parent / name).read_bytes()).hexdigest() == digest
    rows = []
    conditions = meta.get("conditions", ["direct", "given_rules"])
    assert conditions in (["direct"], ["given_rules"], ["direct", "given_rules"])
    for condition in conditions:
        for case in CASES:
            folder = out / condition / case["work_order_id"]
            history = messages(case, condition)
            ep = Episode(case)
            turns = load(folder / "turns.json")
            for i, turn in enumerate(turns, 1):
                assert load(folder / f"request-{i}.json") == dict(SETTINGS,messages=history)
                raw = load(folder / f"response-{i}.json")
                assert raw["model"] == meta["settings"]["model"]
                finish = raw["choices"][0]["finish_reason"]
                _, final, closed = split_response(raw)
                actor = final if closed and finish == "stop" else ""
                obs = ep.step(actor)
                assert turn == {"model_action":actor,"finish":finish,"closed":closed,"observation":obs}
                history.extend([{"role":"assistant","content":actor},{"role":"user","content":json.dumps(obs)}])
            assert ep.done and len(list(folder.glob("response-*.json"))) == len(turns)
            row = dict(condition=condition,case=case["work_order_id"],calls=len(turns),**ep.grade)
            assert row == load(folder / "grade.json")
            rows.append(row)
    saved = load(out / "results.json")
    assert len(saved) == len(rows) and all(row in saved for row in rows)
    return rows


def report(rows):
    conditions = list(dict.fromkeys(row["condition"] for row in rows))
    lines = ["# CU01S evaluation", "",
             "One real Qwen3-4B run per work order and condition. All raw requests, responses, "
             "feature checks and grades were replayed against the original inputs.", "",
             "| Condition | Optimal submissions | All features working | Valid submissions | Model calls |",
             "|---|---:|---:|---:|---:|"]
    for condition in conditions:
        group = [r for r in rows if r["condition"] == condition]
        working = sum(r["submitted"] and all(r["feature_checks"].values()) for r in group)
        lines.append(f"| {condition} | {sum(r['success'] for r in group)}/12 | {working}/12 | "
                     f"{sum(r['submitted'] for r in group)}/12 | {sum(r['calls'] for r in group)} |")
    labels = {"direct": "Direct", "given_rules": "Given rules"}
    lines += ["", "| Work order | " + " | ".join(labels[c] for c in conditions) + " |",
              "|" + "---|" * (1 + len(conditions))]
    for case in CASES:
        pair = [r["reason"] for r in rows if r["case"] == case["work_order_id"]]
        lines.append("| " + " | ".join([case["work_order_id"], *pair]) + " |")
    return "\n".join(lines)+"\n"

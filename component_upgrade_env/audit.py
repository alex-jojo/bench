"""Replay the raw model responses and verify prompts, settings and scores."""
import hashlib
import json
from pathlib import Path

from skill_experiments.model import split_response
from .installation import Episode, messages
from .install_dataset import cases_for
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
    cases = cases_for(meta.get("instances", ["CU01"]))
    for condition in ("direct","given_rules"):
        for case in cases:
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
    instances = sorted({r["case"].split("-", 1)[0] for r in rows})
    lines = ["# Component installation paired evaluation", "",
             "Instances: " + ", ".join(instances) + ".", "",
             "One real Qwen3-4B run per work order and condition. All raw requests, responses, "
             "installation receipts and grades were replayed against the original inputs.", "",
             "| Condition | Accepted | Accepted in minimum calls | Mean process score | Model calls |",
             "|---|---:|---:|---:|---:|"]
    for condition in ("direct","given_rules"):
        group = [r for r in rows if r["condition"] == condition]
        count = len(group)
        process = sum(r["necessary_output_process_score"] for r in group) / count
        lines.append(f"| {condition} | {sum(r['task_success'] for r in group)}/{count} | "
                     f"{sum(r['success_and_optimal'] for r in group)}/{count} | "
                     f"{process:.3f} | {sum(r['calls'] for r in group)} |")
    lines += ["", "| Work order | Direct | Given rules |", "|---|---|---|"]
    reasons = {(r["case"], r["condition"]): (r["terminal_cause"] or "accepted") for r in rows}
    for case in cases_for(instances):
        ident = case["work_order_id"]
        lines.append(f"| {ident} | {reasons[ident, 'direct']} | {reasons[ident, 'given_rules']} |")
    return "\n".join(lines)+"\n"

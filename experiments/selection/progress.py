"""Print queue progress, or export completed outcomes for scoring on the author host."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from experiment import BENCH, ROOT
FAMILIES = ("GB", "PR", "MR", "OL")
METHODS = ("direct", "given_rules", "qwen_twenty", "qwen_one", "trace2skill", "skillpyramid_offline")


def collect():
    plan_file = ROOT/"run-plan.json"
    plan = json.loads(plan_file.read_bytes()) if plan_file.is_file() else {
        "methods":list(METHODS), "planned":3456, "workers":16}
    rows = []
    for path in sorted((ROOT/"results").glob("*/*/cases/*/RESULT.json")):
        item = json.loads(path.read_bytes())
        row = {k:item[k] for k in ("instance", "method", "case", "exact", "calls")}
        for k in ("partial_score", "report_partial_score", "draft", "status", "protocol", "selected", "format_error"):
            if k in item:
                row[k] = item[k]
        rows.append(row)
    pids = {}
    for path in (ROOT/"logs").glob("*.pid"):
        cmd = Path("/proc",path.read_text().strip(),"cmdline")
        try:
            worker = b"selection_baselines.py" if path.stem=="selection_baselines" else b"lanes.py"
            pids[path.stem] = worker in cmd.read_bytes() and cmd.with_name("cwd").resolve() == ROOT
        except FileNotFoundError:
            pids[path.stem] = False
    errors = {}
    for path in (ROOT/"logs").glob("*.log"):
        log = path.read_text(errors="replace")
        if "Traceback (most recent call last)" in log:
            errors[path.stem] = log.count("Traceback (most recent call last)")
    fingerprints = {}
    for p in (BENCH/"tasks/multi_select/onboarding-letter/source/data").glob("OL*/public/test/questions.jsonl"):
        records = [json.loads(line) for line in p.read_bytes().splitlines()]
        fingerprints[p.parents[2].name] = sha256(json.dumps(records,sort_keys=True).encode()).hexdigest()
    return dict(rows=rows,active=pids,exceptions=errors,letter_test_hashes=fingerprints,plan=plan)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--export",action="store_true")
    args = parser.parse_args()
    report = collect()
    if args.export:
        print(json.dumps(report))
    else:
        counts = Counter((r["instance"][:2],r["method"]) for r in report["rows"])
        print("method",*FAMILIES,sep="\t")
        for method in report["plan"]["methods"]:
            print(method,*(counts[f,method] for f in FAMILIES),sep="\t")
        print("Completed",len(report["rows"]),"/",report["plan"]["planned"],
              "active workers",sum(report["active"].values()),"/",report["plan"]["workers"])
        if report["exceptions"]:
            print("Worker exceptions",report["exceptions"])

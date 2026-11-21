"""Print queue progress, or export completed outcomes for scoring on the author host."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
from statistics import fmean

from experiment import BENCH, ROOT, graded_result
METHODS = ("direct", "given_rules", "qwen_twenty", "qwen_one", "trace2skill", "skillpyramid_offline")

def summarize(rows):
    groups = defaultdict(list)
    for row in rows:
        for family in (row["instance"][:2], "All"):
            groups[row["method"], family].append(row)
    return [
        dict(method=method, family=family, completed=len(cases),
             exact_accuracy=fmean(row["exact"] for row in cases),
             mean_partial_score=fmean(row["partial_score"] for row in cases))
        for (method, family), cases in sorted(groups.items())
    ]


def print_summary(summary):
    print("Method", "Environment", "Completed", "Exact accuracy", "Mean partial score", sep="\t")
    for row in summary:
        print(row["method"], row["family"], row["completed"], f"{row['exact_accuracy']:.2%}",
              f"{row['mean_partial_score']:.2%}", sep="\t")


def collect():
    plan_file = ROOT/"run-plan.json"
    plan = json.loads(plan_file.read_bytes()) if plan_file.is_file() else {
        "methods":list(METHODS), "planned":3456, "workers":16}
    rows = []
    for path in sorted((ROOT/"results").glob("*/*/cases/*/RESULT.json")):
        item = graded_result(json.loads(path.read_bytes()))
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
    for p in (BENCH/"onboarding_letter_env/data").glob("OL*/public/test/questions.jsonl"):
        records = [json.loads(line) for line in p.read_bytes().splitlines()]
        fingerprints[p.parents[2].name] = sha256(json.dumps(records,sort_keys=True).encode()).hexdigest()
    return dict(rows=rows,summary=summarize(rows),active=pids,exceptions=errors,letter_test_hashes=fingerprints,plan=plan)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--export",action="store_true")
    args = parser.parse_args()
    report = collect()
    if args.export:
        print(json.dumps(report))
    else:
        print_summary(report["summary"])
        print("Completed",len(report["rows"]),"/",report["plan"]["planned"],
              "active workers",sum(report["active"].values()),"/",report["plan"]["workers"])
        if report["exceptions"]:
            print("Worker exceptions",report["exceptions"])

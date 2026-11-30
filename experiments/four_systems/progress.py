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
    rows = []
    for path in sorted((ROOT/"results").glob("*/*/cases/*/RESULT.json")):
        item = json.loads(path.read_bytes())
        row = {k:item[k] for k in ("instance", "method", "case", "exact", "calls")}
        for k in ("partial_score", "report_partial_score", "process_points", "max_process_points",
                  "process_rate", "process_scoring", "draft", "status"):
            if k in item:
                row[k] = item[k]
        rows.append(row)
    pids = {}
    for path in (ROOT/"logs").glob("*.pid"):
        cmd = Path("/proc",path.read_text().strip(),"cmdline")
        try:
            pids[path.stem] = b"lanes.py" in cmd.read_bytes()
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
    return dict(rows=rows,active=pids,exceptions=errors,letter_test_hashes=fingerprints)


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
        for method in METHODS:
            print(method,*(counts[f,method] for f in FAMILIES),sep="\t")
        print("Completed",len(report["rows"]),"/ 3456; active workers",sum(report["active"].values()),"/ 16")
        if report["exceptions"]:
            print("Worker exceptions",report["exceptions"])

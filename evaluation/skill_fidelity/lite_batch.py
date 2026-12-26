"""Build independent lite batches and verify stored results without contacting a model."""
import csv
import io
import json
import os
from collections import Counter, defaultdict
from statistics import mean
from tempfile import NamedTemporaryFile

from .lite import EFFORT, PROTOCOL, prepare_case, read_prompt, score
from .prepare import HERE, build_input, digest, read_json
from .validate import NAMES

MODEL = "gpt-6.2-sol"
SETTINGS = {"model": MODEL, "effort": EFFORT, "review_protocol": PROTOCOL}
COLUMNS = ("key", "family", "instance", "method", "case_id", "scope")


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as file:
        file.write(value if isinstance(value, bytes) else encode(value))
    os.replace(file.name, path)


def _jobs(manifest):
    jobs = {}
    for job in manifest["jobs"]:
        key = job["key"]
        if not key or "/" in key or "\\" in key or ":" in key or key in jobs:
            raise ValueError(f"Invalid or duplicate job key: {key}")
        jobs[key] = job
    if not jobs:
        raise ValueError("Empty batch")
    return jobs


def prepare(root, source=None, keys=()):
    """Import verified v3 inputs only. Never carry over outputs or receipts."""
    manifest = read_json((source or HERE) / "manifest.json")
    if manifest["review_protocol"] not in ("skill_fidelity_v3", "skill_fidelity_v3_lite", PROTOCOL):
        raise ValueError("Expected a v3 input manifest")
    jobs = _jobs(manifest)
    if set(keys) - jobs.keys():
        raise ValueError(f"Unknown job keys: {sorted(set(keys) - jobs.keys())}")
    prompt = read_prompt()
    inputs, plan = {}, []
    for key, job in jobs.items():
        if keys and key not in keys:
            continue
        raw = ((source / "inputs" / (key + ".json")).read_bytes() if source
               else encode(build_input(job, manifest["review_protocol"])))
        if not digest(raw) == job["input_sha256"] == job.get("source_input_sha256", job["input_sha256"]):
            raise ValueError(f"Original input changed: {key}")
        case = prepare_case(json.loads(raw))
        if case["requirements"]["coverage_scope"] != job["scope"]:
            raise ValueError(f"Scope mismatch: {key}")
        inputs[key] = raw
        plan.append({**{k: job[k] for k in COLUMNS}, "source_input_sha256": job["input_sha256"],
                     "input_sha256": job["input_sha256"]})
    root.mkdir(parents=True, exist_ok=False)
    write(root / "prompt.txt", prompt)
    for key, raw in inputs.items():
        write(root / "inputs" / (key + ".json"), raw)
    write(root / "manifest.json", {**SETTINGS, "prompt_sha256": digest(prompt), "jobs": plan})
    return len(plan)


def load(root):
    manifest = read_json(root / "manifest.json")
    prompt = (root / "prompt.txt").read_bytes()
    if any(manifest[k] != v for k, v in SETTINGS.items()):
        raise ValueError(f"Expected a {PROTOCOL} manifest for {MODEL} at {EFFORT} effort")
    if prompt != read_prompt() or digest(prompt) != manifest["prompt_sha256"]:
        raise ValueError("Prompt differs from the lite protocol")
    jobs = _jobs(manifest)
    for key, job in jobs.items():
        raw = (root / "inputs" / (key + ".json")).read_bytes()
        case = prepare_case(json.loads(raw))
        if (not digest(raw) == job["input_sha256"] == job["source_input_sha256"]
                or case["requirements"]["coverage_scope"] != job["scope"]):
            raise ValueError(f"Invalid lite input: {key}")
        job["case"] = case
    return jobs, prompt


def request_for(job, prompt):
    payload = json.dumps(job["case"], ensure_ascii=False, separators=(",", ":")).encode()
    return prompt.replace(b"{{CASE_JSON}}", payload)


def identity(job, prompt):
    return {"model": MODEL, "reasoning_effort": EFFORT, "review_protocol": PROTOCOL,
            "prompt_sha256": digest(prompt), "input_sha256": job["input_sha256"],
            "request_sha256": digest(request_for(job, prompt))}


def verified(root, job, prompt):
    name = job["key"] + ".json"
    receipt = read_json(root / "receipts" / name)
    raw = (root / "results" / name).read_bytes()
    expected = {**identity(job, prompt), "result_sha256": digest(raw)}
    if any(receipt.get(k) != v for k, v in expected.items()):
        raise ValueError(f"Receipt mismatch: {name}")
    review = json.loads(raw)
    points = score(job["case"], review)
    return {"score_0_to_4": points, **{d["name"]: d["verdict"] for d in review["dimensions"]}}


def report(root, jobs, completed):
    """Count definite verdicts per dimension independently of the optional total."""
    def save(name, rows):
        buf = io.StringIO(newline="")
        csv_writer = csv.DictWriter(buf, fieldnames=list(rows[0]))
        csv_writer.writeheader()
        csv_writer.writerows(rows)
        write(root / "report" / name, buf.getvalue().encode("utf-8-sig"))

    units, methods, dimensions = [], [], []
    groups = defaultdict(list)
    for key, job in jobs.items():
        result = completed.get(key, {})
        row = {k: job[k] for k in COLUMNS}
        row.update(verified=key in completed, score_0_to_4=result.get("score_0_to_4"))
        row.update({n: result.get(n, "") for n in NAMES})
        units.append(row)
        groups[job["method"]].append(row)
    for method, rows in sorted(groups.items()):
        scored = defaultdict(list)
        for row in rows:
            if row["score_0_to_4"] is not None:
                scored[row["family"], row["instance"]].append(row["score_0_to_4"])
        done = sum(r["verified"] for r in rows)
        count = sum(map(len, scored.values()))
        methods.append(dict(method=method, planned_units=len(rows), verified_units=done,
                            numeric_units=count, verified_without_numeric_score=done-count,
                            scored_instances=len(scored), instance_macro_mean_out_of_4=(
                                round(mean(mean(a) for a in scored.values()), 6) if scored else None)))
        for name in NAMES:
            c = Counter(r[name] for r in rows if r["verified"])
            definite = c["Found"] + c["Not found in this review"]
            dimensions.append(dict(method=method, dimension=name, found=c["Found"],
                                   not_found=c["Not found in this review"],
                                   insufficient_evidence=c["Insufficient evidence"],
                                   not_applicable=c["Not applicable"], definite=definite,
                                   defect_rate_pct=round(100 * c["Found"] / definite, 6) if definite else None))
    save("unit_scores.csv", units)
    save("method_summary.csv", methods)
    save("dimension_summary.csv", dimensions)

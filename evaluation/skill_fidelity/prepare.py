"""Rebuild the frozen Sol and Astra rule-only reviewer inputs from published skills."""
import argparse
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
REPOSITORY = HERE.parents[1]
TRAJECTORY = re.compile(r'<trajectory_skill id="([^"]+)">\n(.*?)\n</trajectory_skill>', re.S)


def read_json(path):
    return json.loads(path.read_bytes())


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def build_input(job, protocol):
    source = (REPOSITORY / job["source_path"]).read_bytes()
    if digest(source) != job["source_sha256"]:
        raise ValueError(f"Published skill has changed: {job['source_path']}")
    body = source.decode("utf-8")
    if job["method"] == "qwen_twenty":
        skills = [{"id": m[1], "text": m[0]} for m in TRAJECTORY.finditer(body)]
        if len({s["id"] for s in skills}) != 20 or len(skills) != 20 or "\n\n".join(s["text"] for s in skills) != body:
            raise ValueError(f"Invalid ordered twenty-skill set: {job['key']}")
    else:
        skills = [{"id": "S1", "text": body}]
    grounding = read_json(HERE / "rules" / job["family"] / (job["instance"] + ".json"))
    if job["scope"] not in ("instance-wide", "task-specific"):
        raise ValueError(f"Missing or invalid benchmark scope: {job['key']}")
    return {
        "case_id": digest(job["key"].encode())[:20],
        "final_skills": skills,
        "reference_rules": grounding["reference_rules"],
        "requirements": {"review_protocol": protocol, "coverage_scope": job["scope"], **grounding["requirements"]},
    }


def prepare(destination):
    manifest = read_json(HERE / "manifest.json")
    prompt = (HERE / manifest["prompt_source"]).read_bytes()
    if digest(prompt) != manifest["prompt_sha256"]:
        raise ValueError("Prompt differs from the frozen version")
    payloads = {}
    for job in manifest["jobs"]:
        case = build_input(job, manifest["review_protocol"])
        raw = (json.dumps(case, ensure_ascii=False, indent=2) + "\n").encode()
        if digest(raw) != job["input_sha256"]:
            raise ValueError(f"Reviewer input differs from the manifest: {job['key']}")
        payloads[job["key"]] = raw
    destination.mkdir(parents=True, exist_ok=True)
    for key, raw in payloads.items():
        (destination / (key + ".json")).write_bytes(raw)
    return len(payloads)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    print(f"Prepared {prepare(parser.parse_args().destination)} verified inputs.")

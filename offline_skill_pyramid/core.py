"""Import frozen first finals without loading trajectories, tasks, or answers."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from . import UPSTREAM_COMMIT

ENVIRONMENTS = {"mail_mixed": ("MX", "H", "individual_skills"),
                "puzzle": ("P", "H", "individual_skills"),
                "pr01_suite": ("PR", "R", "individual_skills"),
                "workflow_dependency": ("W", "R", "individual")}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(Path(path).read_bytes())


def digest(body):
    return hashlib.sha256(body).hexdigest()


def sha(path):
    return digest(Path(path).read_bytes())


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = value if isinstance(value, bytes) else (value.encode("utf-8") if isinstance(value, str) else
            (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8"))
    path.write_bytes(body)


def tree(root):
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(Path(root).rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts}


def upstream(path):
    path = Path(path).resolve()
    revision = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    dirty = subprocess.check_output(["git", "-C", str(path), "status", "--porcelain"], text=True)
    require(revision == UPSTREAM_COMMIT and not dirty, "SkillPyramid must be clean at the pinned revision")
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(path))
    import skill_pyramid.api as api
    require(Path(api.__file__).resolve().is_relative_to(path), "Another skill_pyramid package is already imported")
    return api


def checked_spec(spec):
    env, iid = spec["environment"], spec["instance"]
    require(env in ENVIRONMENTS, "Unknown environment")
    prefix, trace, folder = ENVIRONMENTS[env]
    require(bool(re.fullmatch(prefix + r"\d{2}", iid)) and 1 <= int(iid[len(prefix):]) <= 12,
            "Invalid instance for environment")
    require(type(spec.get("current_environment_compatible")) is bool and bool(spec.get("version")),
            "Specify the source version and whether it matches the current environment")
    require(Path(spec["source_run"]).is_absolute(), "Source run must be absolute")
    run = Path(spec["source_run"]).resolve()
    base = run / "conditions/qwen_twenty/instances" / iid
    ids = [f"{trace}{i:02d}" for i in range(1, 21)]
    return run, base, base / folder, ids


def load_calls(run):
    calls = {}
    for path in sorted((run / "calls").glob("*/CALL_STATE.json")):
        state = read(path)
        md = state.get("metadata", {})
        if md.get("condition") != "qwen_twenty":
            continue
        phase = md.get("phase", "")
        ident = md.get("trace") if phase == "induction" else phase.removeprefix("induction/") if phase.startswith("induction/") else None
        if not ident:
            continue
        per_instance = calls.setdefault(md["instance"], {})
        require(ident not in per_instance, "Multiple saved induction attempts for " + md["instance"] + "/" + ident)
        per_instance[ident] = (path, state)
    return calls


def inspect(spec, call_cache=None):
    run, base, folder, ids = checked_spec(spec)
    calls = load_calls(run).get(spec["instance"], {}) if call_cache is None else call_cache
    workflow = spec["environment"] == "workflow_dependency"
    manifest = run / ("CONFIG.json" if workflow else "manifest.json")
    source_metadata = read(manifest)
    require(spec["instance"] in source_metadata.get("instances", []), "Instance absent from source manifest")
    if not workflow:
        require(source_metadata.get("environment") == spec["environment"], "Source environment differs")
    result = inspect_finals(base, folder, ids, calls, workflow=workflow)
    result["source_hashes"][str(manifest)] = sha(manifest)
    result["source_metadata"] = {k: source_metadata[k] for k in ("environment", "prompt_profile", "settings")
                                 if k in source_metadata}
    return result


def inspect_finals(base, folder, ids, calls, *, workflow=False, enable_thinking=True):
    """Verify the ordered individual files against their original calls and combined freeze."""
    require(folder.is_dir(), "individual skill directory is not present yet")
    require({p.stem for p in folder.glob("*.md")} == set(ids), "Exactly the expected twenty skills are required")
    require(not any((base / n).exists() for n in ("INCOMPLETE_SKILLS.json", "EXTRACTION_FAILED.json")),
            "The source set has an extraction-failure marker")
    source_hashes, records, parts = {}, [], []
    for ident in ids:
        path = folder / (ident + ".md")
        body = path.read_bytes()
        text = body.decode("utf-8")
        require(bool(text.strip()), "Empty source skill: " + ident)
        require(ident in calls, "Missing original model response: " + ident)
        state_path, state = calls[ident]
        require(state.get("source") == "actual_model_api" and state.get("status") == "response_saved"
                and state.get("attempt") == 1 and state.get("thinking_closed") is True
                and state.get("finish_reason") == "stop", "Not a complete first actual-model final: " + ident)
        raw_path, final_path = state_path.parent / "raw_response.json", state_path.parent / "final.txt"
        from skill_experiments.model import configured_response
        raw = read(raw_path)
        _, final, closed = configured_response(raw, enable_thinking)
        choice, = raw["choices"]
        require(closed and choice["finish_reason"] == "stop" and final.encode("utf-8") == body
                and final_path.read_bytes() == body, "Skill differs from its saved first raw final: " + ident)
        for p in (path, state_path, raw_path, final_path):
            source_hashes[str(p)] = sha(p)
        records.append({"id": ident, "source_path": str(path), "sha256": digest(body), "bytes": len(body),
                        "call_state": str(state_path), "output_budget": state["output_budget"]})
        parts.append((ident, text))
    if workflow:
        joined = "\n\n".join("## Training record " + ident + "\n" + text for ident, text in parts).encode("utf-8")
    else:
        from skill_experiments.pipeline import concatenate
        joined = concatenate(parts).encode("utf-8")
    combined = base / "SKILL.md"
    require(combined.read_bytes() == joined, "Source combined skill is not the original ordered twenty-part concatenation")
    marker = base / ("SKILL_INDEX.json" if workflow else "FROZEN.json")
    frozen = read(marker)
    require(frozen.get("sha256") == digest(joined), "Source frozen hash differs")
    if workflow:
        require([(x["trace"], x["sha256"], x["bytes"]) for x in frozen["parts"]] ==
                [(x["id"], x["sha256"], x["bytes"]) for x in records], "Source per-skill index differs")
    else:
        require(frozen.get("bytes") == len(joined) and frozen.get("manual_edits") is False,
                "Source was not frozen as an unedited complete set")
    for p in (combined, marker):
        source_hashes[str(p)] = sha(p)
    return {"records": records, "source_hashes": source_hashes, "parts": parts,
            "source_combined_sha256": digest(joined)}


def title(body):
    # Semantic indexing metadata only: never summarize, repair, or re-extract.
    for line in body.splitlines():
        match = re.match(r"^\s*#{1,6}\s+(.+)", line)
        if match:
            return match[1].strip()
    return next((l.strip() for l in body.splitlines() if l.strip() and not l.strip().startswith(("```", "---"))),
                "Reusable skill from a recorded training episode")


def wrap(spec, ident, raw):
    name = "-".join((spec["environment"].replace("_", "-"), spec["instance"].lower(), ident.lower()))
    header = "---\nname: " + name + "\ndescription: " + json.dumps(title(raw.decode("utf-8")), ensure_ascii=False) + "\n---\n"
    return header.encode("utf-8") + raw


def verify_prepared(root):
    root = Path(root).resolve()
    receipt = read(root / "PREPARED.json")
    actual = tree(root)
    actual.pop("PREPARED.json", None)
    require(actual == receipt["prepared_hashes"], "Prepared input file set or bytes changed")
    return resolve_receipt_paths(receipt, root)


def resolve_receipt_paths(receipt, root):
    receipt["upstream"] = str((root / receipt["upstream"]).resolve())
    for group in receipt["groups"]:
        group["source_run"] = str((root / group["source_run"]).resolve())
    return receipt


def prepare(config, out):
    base = Path.cwd()
    if isinstance(config, (str, Path)):
        path = Path(config).resolve()
        base, config = path.parent, read(path)
    require(config.get("schema") == "offline_skill_pyramid_sources_v1", "Wrong source-plan schema")
    config = {**config, "upstream": str((base / config["upstream"]).resolve()),
              "sources": [{**spec, "source_run": str((base / spec["source_run"]).resolve())}
                          for spec in config["sources"]]}
    api = upstream(config["upstream"])
    del api
    out = Path(out).resolve()
    require(not out.exists(), "Preparation requires a fresh output directory")
    specs = config["sources"]
    keys = [(s["environment"], s["instance"]) for s in specs]
    require(len(keys) == len(set(keys)), "Duplicate environment/instance selections")
    for spec in specs:
        checked_spec(spec)
    out.mkdir(parents=True, exist_ok=False)
    # Keep saved inputs relative to the prepared directory so a copied tree can be reused.
    plan = {**config, "upstream": os.path.relpath(config["upstream"], out),
            "sources": [{**spec, "source_run": os.path.relpath(spec["source_run"], out)} for spec in specs]}
    write(out / "SOURCE_PLAN.json", plan)
    groups, call_cache = [], {}
    from skill_pyramid.module.repository import SkillCollectionRepository
    for spec, saved_spec in zip(specs, plan["sources"]):
        key = spec["environment"] + "/" + spec["instance"]
        group = {**saved_spec, "key": key}
        try:
            run, _, folder, _ = checked_spec(spec)
            if folder.is_dir() and str(run) not in call_cache:
                call_cache[str(run)] = load_calls(run)
            source = inspect(spec, call_cache.get(str(run), {}).get(spec["instance"], {}))
        except (ValueError, OSError, KeyError) as error:
            group.update(status="unavailable", reason=type(error).__name__ + ": " + str(error))
            groups.append(group)
            continue
        base = out / "groups" / key
        source_body = dict(source)
        del source_body["parts"]
        write(base / "SOURCE_AUDIT.json", source_body)
        for ident, text in source["parts"]:
            raw = text.encode("utf-8")
            write(base / "originals" / (ident + ".md"), raw)
            write(base / "collection/L0" / ident / "SKILL.md", wrap(spec, ident, raw))
        repo = SkillCollectionRepository(base / "collection")
        skills = repo.load_skills()
        require(len(skills) == 20 and len({s.identifier() for s in skills}) == 20,
                "Native repository did not load exactly twenty unique skills")
        for ident, text in source["parts"]:
            effective = repo.load_skill(base / "collection/L0" / ident)
            # Native frontmatter parsing trims outside whitespace; substantive text is unchanged.
            require(effective.content == text.strip(), "Native loader changed source body: " + key + "/" + ident)
        group.update(status="ready" if spec["current_environment_compatible"] else "ready_legacy",
                     group_path="groups/" + key, skill_count=20,
                     total_bytes=sum(r["bytes"] for r in source["records"]))
        groups.append(group)
    receipt = {"schema": "offline_skill_pyramid_prepared_v1", "upstream": plan["upstream"],
               "upstream_commit": UPSTREAM_COMMIT, "groups": groups, "new_model_calls": 0,
               "inputs": "Only frozen individual skill finals; no trajectories, test tasks, policies, or answers",
               "adapter_change": "Unique deterministic name + original first heading as description; original body byte suffix retained",
               "native_limits_preserved": {"relation_analyzer_content_chars_per_skill": 6000,
                                            "bm25_content_chars_per_skill": 1600},
               "prepared_hashes": tree(out)}
    write(out / "PREPARED.json", receipt)
    return resolve_receipt_paths(receipt, out)

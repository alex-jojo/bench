"""Build one instance with the pinned SkillPyramid offline CLI and freeze its outputs."""
from collections import Counter
from contextlib import closing
import hashlib
import json
import logging
from pathlib import Path
import re
import subprocess
import sys
from unittest.mock import patch

import yaml


REVISION = "a0284bda729284c843f0caaba412bfca2d445947"
STAGES = ["a", "b", "c", "d"]


def tree_hashes(root):
    return {
        path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(root.rglob("*")) if path.is_file()
    }


def build(iid, seed_collection, group_dir, model, upstream):
    """Build in a fresh group_dir/build and return the JSON-ready build receipt.

    pyramid_dir is the generated collection to pass to skill_create. receipt_path
    is published atomically only after all stages and output checks succeed.
    """
    upstream = Path(upstream).resolve(strict=True)
    seed_collection = Path(seed_collection).resolve(strict=True)
    build_dir = Path(group_dir).resolve() / "build"
    revision = subprocess.check_output(["git", "-C", str(upstream), "rev-parse", "HEAD"], text=True).strip()
    changed = subprocess.check_output(["git", "-C", str(upstream), "diff", "--name-only", "HEAD"], text=True)
    if revision != REVISION or changed.strip():
        raise ValueError(f"Unexpected SkillPyramid source at {upstream}: revision={revision}, diff={changed}")

    sys.dont_write_bytecode = True
    if str(upstream) not in sys.path[:1]:
        sys.path.insert(0, str(upstream))
    from skill_pyramid import run_pipeline as cli
    from skill_pyramid.llm import target_model
    from skill_pyramid.module.repository import SkillCollectionRepository

    if Path(cli.__file__).resolve() != upstream / "skill_pyramid/run_pipeline.py":
        raise RuntimeError(f"Loaded a different CLI: {cli.__file__}")
    source = SkillCollectionRepository(seed_collection).load_skills()
    seed_ids = {skill.identifier() for skill in source}
    if len(source) != 20 or len(seed_ids) != 20 or any(not skill.content.strip() for skill in source):
        raise ValueError(f"{iid}: expected twenty distinct, nonempty training skills")
    seed_files = tree_hashes(seed_collection)

    build_dir.mkdir(parents=True, exist_ok=False)
    config = yaml.safe_load((upstream / "config.example.yaml").read_text(encoding="utf-8"))
    config["model"].update(name=model.model_name, base_url="", api_key="")
    config["embedding"].update(name="", base_url="", api_key="")
    config["paths"].update(skill_collection_root=str(seed_collection), generated_collection_root=str(build_dir / "pyramid"))
    config["consolidation"]["similarity_backend"] = "bm25"
    config["pyramid"].update(stages=STAGES.copy(), cluster_backend="bm25")
    config_path = build_dir / "config.yaml"
    config_path.write_text(yaml.safe_dump(config, sort_keys=False, allow_unicode=True), encoding="utf-8")
    argv = [str(config_path), "--similarity-backend", "bm25"]

    logger = logging.getLogger("skill_pyramid")
    previous_level = logger.level
    with closing(logging.FileHandler(build_dir / "native.log", encoding="utf-8")) as handler:
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        try:
            with patch.object(target_model, "TargetModelAdapter", return_value=model) as factory:
                status = cli.main(argv)
                factory.assert_called_once()
            if hasattr(model, "raise_if_failed"):
                model.raise_if_failed()
            elif getattr(model, "last_error", None):
                raise RuntimeError(f"{iid}: target model failed: {model.last_error}")
            if status != 0:
                raise RuntimeError(f"{iid}: offline CLI exited with {status}")
        finally:
            logger.removeHandler(handler)
            logger.setLevel(previous_level)

    reports = list(build_dir.glob("pyramid-*/pyramid_report.json"))
    if len(reports) != 1:
        raise RuntimeError(f"{iid}: expected one native pyramid_report.json, found {len(reports)}")
    report_path, = reports
    pyramid = report_path.parent
    report = json.loads(report_path.read_bytes())
    if not all(isinstance(report.get(key), dict) for key in ("phase_a_report", "phase_b", "phase_c", "phase_d")):
        raise RuntimeError(f"{iid}: native report does not contain all four phases")
    extraction = json.loads((pyramid / "merged/merged_skills.json").read_bytes())
    if extraction["source_skill_count"] != len(seed_ids):
        raise RuntimeError(f"{iid}: native consolidation reports a different number of training skills")

    active = SkillCollectionRepository(pyramid).load_skills()
    active_ids = {skill.identifier() for skill in active}
    if not active or len(active_ids) != len(active):
        raise RuntimeError(f"{iid}: final collection is empty or contains duplicate identities")
    levels = Counter()
    for skill in active:
        directory = Path(skill.metadata["source_skill_dir"]).resolve().relative_to(pyramid)
        if (len(directory.parts) != 2 or not re.fullmatch(r"L\d+", directory.parts[0])
                or directory.name != skill.identifier() or not skill.content.strip()
                or not (pyramid / directory / "SKILL.md").is_file()):
            raise RuntimeError(f"{iid}: invalid final skill at {directory}")
        levels[directory.parts[0]] += 1
    if tree_hashes(seed_collection) != seed_files:
        raise RuntimeError(f"{iid}: seed collection changed during build")

    receipt_path = build_dir / "BUILD_RECEIPT.json"
    receipt = {
        "instance": iid, "upstream": str(upstream), "upstream_commit": revision,
        "entrypoint": "skill_pyramid.run_pipeline.main", "argv": argv, "stages": STAGES.copy(),
        "model": model.model_name, "seed_collection": str(seed_collection),
        "seed_count": len(seed_ids), "seed_ids": sorted(seed_ids), "seed_files": seed_files,
        "pyramid_dir": str(pyramid), "receipt_path": str(receipt_path),
        "report_path": str(report_path), "node_count": len(active), "layer_counts": dict(sorted(levels.items())),
        "retained_seed_ids": sorted(seed_ids & active_ids), "new_active_ids": sorted(active_ids - seed_ids),
        "absent_seed_ids": sorted(seed_ids - active_ids), "pyramid_files": tree_hashes(pyramid),
    }
    temporary = receipt_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(receipt_path)
    return receipt

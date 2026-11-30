"""Prepare and verify frozen mixed-mail seed collections."""
import argparse
import json
from pathlib import Path

from .core import prepare, read, require, sha, verify_prepared
from skill_experiments.adapters import create_adapter


ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "experiments/skill_experiments/configs/mail_mixed.json"
PREPARED = ROOT / "storage/skill_pyramid/mail_core12_english_v1/prepared"
INSTANCES = tuple(f"MX{i:02}" for i in range(1, 13))


def current_adapter(config):
    require(config["environment"] in ("mail", "mail_mixed"), "Select the current mixed-mail suite")
    adapter = create_adapter("mail_mixed", config["data"], config.get("prompt_dir"))
    require(tuple(adapter.instances()) == INSTANCES, "Expected MX01 through MX12")
    for iid in INSTANCES:
        adapter.training(iid)
        questions = adapter.questions(iid)
        require(len(questions) == len({q["id"] for q in questions}) == 12, "Expected twelve distinct core questions in " + iid)
    return adapter


def prepare_seeds(adapter, source, destination):
    """Import first complete Qwen20 finals after matching the original training inputs."""
    source = Path(source).resolve()
    manifest = read(source / "manifest.json")
    require(manifest["environment"] == "mail_mixed", "Expected Qwen20 skills from mixed mail")
    if adapter.bool_protocol:
        require(manifest["prompt_profile"] == adapter.prompt_profile,
                "Frozen seeds use a different Boolean skill trajectory format")
    from .core import load_calls
    calls = load_calls(source)
    specs = []
    for iid in INSTANCES:
        rel = f"instances/{iid}/training20/trajectories.jsonl"
        digest = sha(adapter.data / rel)
        require(sha(source / "provenance/data" / rel) == manifest["data_sha256"][rel] == digest,
                "Frozen Qwen20 training inputs differ for " + iid)
        for row in adapter.training(iid):
            ident = adapter.training_id(row)
            state_path, _ = calls[iid][ident]
            saved = read(state_path.parent / "request.json")
            require(saved["messages"] == adapter.induction_messages(iid, ident),
                    f"Frozen seed {iid}/{ident} uses a different induction prompt.")
        specs.append({"environment": "mail_mixed", "instance": iid, "source_run": str(source),
                      "version": manifest["prompt_profile"], "current_environment_compatible": True,
                      "training_sha256": digest})
    return prepare({"schema": "offline_skill_pyramid_sources_v1", "upstream": str(ROOT / "baselines/upstream/skill_pyramid"),
                    "sources": specs}, destination)


def mail_groups(adapter, prepared):
    receipt = verify_prepared(prepared)
    groups = [g for g in receipt["groups"] if g["environment"] == "mail_mixed"]
    require(sorted(g["instance"] for g in groups) == list(INSTANCES), "Prepare all twelve current mail groups first")
    for group in groups:
        iid = group["instance"]
        require(group["key"] == f"mail_mixed/{iid}" and group["group_path"] == "groups/" + group["key"],
                "Unexpected prepared group path")
        if adapter.bool_protocol:
            require(group["version"] == adapter.prompt_profile, "Prepared seeds use a different trajectory format")
        require(group["status"] == "ready" and group["skill_count"] == 20,
                "Incomplete frozen Qwen20 inputs for " + iid)
        prefix = group["group_path"] + "/collection/"
        group["collection_hashes"] = {p[len(prefix):]: digest for p, digest in receipt["prepared_hashes"].items()
                                      if p.startswith(prefix)}
        require(sha(adapter.root(iid) / "training20/trajectories.jsonl") == group["training_sha256"],
                "Prepared skills do not match current training data for " + iid)
    return groups, receipt["prepared_hashes"]


def main(argv=None, *, default_seeds='qwen20'):
    from skill_experiments.__main__ import load_config
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare-seeds", "check"))
    parser.add_argument("--config", type=Path, default=CONFIG)
    parser.add_argument("--prepared", type=Path, default=PREPARED)
    parser.add_argument("--seeds", choices=("qwen20", "optimizer"), default=default_seeds)
    parser.add_argument("--source-run", type=Path, help="Completed mixed-mail qwen_twenty run for prepare-seeds")
    args = parser.parse_args(argv)
    config = load_config(args.config)
    adapter = current_adapter(config)
    prepared = args.prepared.resolve()
    if args.mode == "prepare-seeds":
        if args.source_run is None or args.seeds != "qwen20":
            parser.error("prepare-seeds requires --source-run")
        prepare_seeds(adapter, args.source_run, prepared)
    if args.seeds == "optimizer":
        groups = [{"instance": iid} for iid in INSTANCES]
        prepared = None
    else:
        groups, _ = mail_groups(adapter, prepared)
    plan = {"data": str(adapter.data), "seeds": args.seeds, "prepared": str(prepared) if prepared else None,
            "instances": {g["instance"]: len(adapter.questions(g["instance"])) for g in groups}}
    print(json.dumps({**plan, "planned": sum(plan["instances"].values()), "model_calls": 0}))


if __name__ == "__main__":
    main()

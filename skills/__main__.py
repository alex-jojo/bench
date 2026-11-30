"""Locate the historical Qwen leaves for one published benchmark instance."""
import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "skillpyramid_prompt_split_20261114_161919/english_seed_hashes.json"
COLLECTIONS = {
    "boolean": ("MX", "mail_mixed"),
    "multi_select": ("PR", "pr01_suite"),
    "state_prediction": ("P", "puzzle"),
    "dependency": ("W", "workflow_dependency"),
}


def lookup(family, instance):
    prefix, collection = COLLECTIONS[family]
    if instance not in {f"{prefix}{i:02}" for i in range(1, 13)}:
        raise ValueError(f"Published {family} collection covers {prefix}01 through {prefix}12")
    store = ROOT / "storage/skill_pyramid"
    group = f"{collection}/{instance}/collection/L0/"
    if family == "boolean":
        prepared = store / "mail_core12_english_v1/prepared"
        receipt = prepared / "PREPARED.json"
        hashes = json.loads(receipt.read_bytes())["prepared_hashes"] if receipt.is_file() else None
        base = prepared
        group = "groups/" + group
        history = ROOT / "storage/balanced_mail_order_en_v1/mail/instances" / instance / "training20/trajectories.jsonl"
        keys = [group + json.loads(row)["id"] + "/SKILL.md" for row in history.read_bytes().splitlines()]
    else:
        receipt = SNAPSHOT
        hashes = json.loads(receipt.read_bytes())
        base = store / "english_seeds_v1" / collection / "prepared/groups"
        keys = sorted(key for key in hashes if key.startswith(group))
    if len(set(keys)) != 20 or len(keys) != 20:
        raise ValueError(f"Expected 20 distinct published leaves for {instance}")

    leaves = []
    for key in keys:
        path = base / key
        digest = hashes[key] if hashes is not None else None
        state = "missing"
        if path.is_file():
            if digest is None:
                state = "present_without_receipt"
            else:
                state = "verified" if hashlib.sha256(path.read_bytes()).hexdigest() == digest else "hash_mismatch"
        leaves.append({"path": path.relative_to(ROOT).as_posix(), "sha256": digest, "status": state})
    return {"family": family, "instance": instance, "collection": collection,
            "receipt": receipt.relative_to(ROOT).as_posix(), "receipt_available": hashes is not None, "leaves": leaves}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=COLLECTIONS)
    parser.add_argument("instance")
    args = parser.parse_args()
    try:
        result = lookup(args.family, args.instance)
    except (KeyError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return int(any(leaf["status"] == "hash_mismatch" for leaf in result["leaves"]))


if __name__ == "__main__":
    raise SystemExit(main())

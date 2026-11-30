"""Prepare or refine one public checkout seed per store from its twenty observed outcomes."""
import argparse
from dataclasses import asdict
import subprocess
from pathlib import Path

from .environment import DATA_DIR, list_instances
from .run_trace2skill import CheckoutEvidence, PROFILE, ROOT, read
from skill_experiments.__main__ import token_counter
from skill_experiments.model import ContextLimit, HttpTransport, IncompleteSkill, RecordedModel, Settings, save
from skill_experiments.skillrefiner import PROTOCOL, SkillRefiner, prepare


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "build"))
    parser.add_argument("--instances", nargs="+", choices=list_instances())
    parser.add_argument("--gpu", type=int)
    parser.add_argument("--endpoint")
    parser.add_argument("--tokenizer", type=Path, default=ROOT / "storage/models/Qwen3-4B")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    stores = args.instances or list_instances()
    if len(stores) != len(set(stores)):
        parser.error("Duplicate store")
    if args.mode == "build" and args.gpu is None:
        parser.error("Build requires --gpu")
    adapter = CheckoutEvidence(PROFILE, DATA_DIR / "instances")
    args.out.mkdir(parents=True, exist_ok=False)
    if args.mode == "prepare":
        for store in stores:
            prepare(adapter, store, args.out / "instances" / store)
        return
    settings = Settings(**read(ROOT / "experiments/skill_experiments/configs/mail_mixed.json")["settings"])
    uuid = subprocess.check_output(["nvidia-smi", "-i", str(args.gpu), "--query-gpu=uuid",
                                    "--format=csv,noheader"], text=True).strip()
    endpoints = {"extraction": {"base_url": args.endpoint or f"http://127.0.0.1:{18000 + args.gpu}/v1",
                                "gpu_index": args.gpu, "gpu_uuid": uuid}}
    transport = HttpTransport(endpoints, settings)
    health = transport.check(["extraction"], {"extraction": settings.extraction_tokens})
    model = RecordedModel(args.out, settings, token_counter(args.tokenizer), transport, actual=True, endpoints=endpoints)
    refiner = SkillRefiner()
    manifest = {"protocol": PROTOCOL, "settings": asdict(settings), "health": health,
                "instances": stores, "completed": [], "partial_format_instances": [], "failed": {}}
    save(args.out / "manifest.json", manifest)
    try:
        for store in stores:
            try:
                folder = args.out / "instances" / store
                refiner.extract(adapter, store, folder, model)
                manifest["completed"].append(store)
                if read(folder / "FROZEN.json")["format_status"] == "partial":
                    manifest["partial_format_instances"].append(store)
            except (IncompleteSkill, ContextLimit) as exc:
                manifest["failed"][store] = str(exc)
            save(args.out / "manifest.json", manifest)
    finally:
        save(args.out / "CALL_LEDGER.json", model.calls)
    if manifest["failed"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()

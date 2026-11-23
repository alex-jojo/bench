"""Order checkout benchmark with the pinned Combined Trace2Skill evolver."""
import argparse
from collections import Counter
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import traceback

from order_checkout_env.environment import DATA_DIR, OrderEnvironment, list_instances
from order_checkout_env.public_structure import PUBLIC_STRUCTURE, with_public_structure
from skill_experiments.__main__ import token_counter
from order_checkout_env.mail_style import checkout_messages, score_submission
from skill_experiments.model import HttpTransport, IncompleteSkill, ContextLimit, RecordedModel, Settings, save
from skill_experiments.bool_protocol import SKILL_SCHEMA, SKILL_SOURCE, skill_outcome, skill_trajectory
from skill_experiments.trace2skill import UpstreamTrace2Skill

ROOT = Path(__file__).absolute().parents[1]
PROFILE = Path(__file__).absolute().with_name("checkout_trace2skill_profile.json")
TRACES = DATA_DIR / "instances"
UPSTREAM = ROOT / "Trace2Skill"


def read(path):
    return json.loads(path.read_bytes())


class CheckoutEvidence:
    record_mode = "combined"
    skill_schema = SKILL_SCHEMA

    def __init__(self, profile, evidence_root):
        self.profile = read(profile)
        self.evidence_root = evidence_root

    def instances(self):
        return sorted(path.name for path in self.evidence_root.glob("OD[0-9][0-9]") if path.is_dir())

    def seed(self):
        return self.profile["initial_SKILL.md"]

    def evolution_system(self, stage):
        return self.profile[stage + "_system.txt"] + "\n\n" + PUBLIC_STRUCTURE

    def training(self, instance):
        root = self.evidence_root / instance / "training20"
        data = (root / "trajectories.jsonl").read_bytes()
        contract = read(root / "LABEL_CONTRACT.json")
        if hashlib.sha256(data).hexdigest() != contract["trajectory_sha256"]:
            raise ValueError("Training trajectory checksum mismatch")
        records = [json.loads(line) for line in data.splitlines()]
        if [r["id"] for r in records] != [f"H{i:02}" for i in range(1, 21)] or Counter(
                self.success(r) for r in records) != {True: 10, False: 10}:
            raise ValueError("Expected twenty separate trajectories with balanced feedback")
        return [skill_trajectory("OD", row) for row in records]

    def success(self, row):
        if set(row) == {"id", "initial_observation", "steps"}:
            return skill_outcome(row)
        step, = row["steps"]
        feedback = step["observation"]
        if (set(feedback) != {"task_success", "terminal", "label_correct"} or not feedback["terminal"]
                or feedback["label_correct"] is not row["task_success"] or feedback["task_success"] is not row["task_success"]
                or type(row["task_success"]) is not bool or set(row["initial_observation"]) != {"task", "order", "options"}):
            raise ValueError("Expected terminal correctness-only feedback")
        return row["task_success"]

    def training_id(self, row):
        return row["id"]

    def induction_messages(self, instance, trace_id=None):
        from order_checkout_env.run_skill20 import induction_messages
        rows = self.training(instance)
        if trace_id is not None:
            rows = [row for row in rows if row["id"] == trace_id]
            if len(rows) != 1:
                raise ValueError("Unknown checkout training record.")
        return induction_messages(rows)

    def analysis_messages(self, row):
        kind = "success" if self.success(row) else "error"
        if "synthetic" in row:
            row = skill_trajectory("OD", row)
        body = self.profile[kind + "_analysis_user.txt"].replace("{agent_log}", json.dumps(row, ensure_ascii=False))
        return with_public_structure([{"role": "system", "content": self.profile[kind + "_analysis_system.txt"]},
                {"role": "user", "content": SKILL_SOURCE + "\n" + body}])


def main(args):
    stores = args.instances or list_instances()
    if len(set(stores)) != len(stores) or set(stores) - set(list_instances()):
        raise ValueError("Unknown or repeated store")
    if not args.prepare and args.gpu is None:
        raise ValueError("--gpu is required to run inference")
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    summary = {"status": "preparing", "instances": stores, "method": "trace2skill",
               "planned": 12 * len(stores), "completed": 0, "correct": 0, "failed_instances": []}
    save(out / "summary.json", summary)
    try:
        profile = out / "provenance/checkout_profile.json"
        save(profile, PROFILE.read_bytes())
        save(out / "provenance/run_trace2skill.py", Path(__file__).read_bytes())
        settings = Settings(**read(ROOT / "skill_experiments/configs/mail_mixed.json")["settings"])
        extractor = UpstreamTrace2Skill(UPSTREAM)
        extractor.check()
        for path in extractor.runtime_sources():
            save(out / "provenance" / path.name, path.read_bytes())
        counter = token_counter(ROOT / "storage/models/Qwen3-4B")
        endpoints = {}
        if not args.prepare:
            uuid = subprocess.check_output(["nvidia-smi", "-i", str(args.gpu), "--query-gpu=uuid",
                                            "--format=csv,noheader"], text=True).strip()
            endpoint = {"base_url": args.endpoint or f"http://127.0.0.1:{18000+args.gpu}/v1",
                        "gpu_index": args.gpu, "gpu_uuid": uuid}
            endpoints = {"extraction": endpoint, "test": endpoint}
        transport = HttpTransport(endpoints, settings)
        if not args.prepare:
            health = transport.check(endpoints, {"extraction": settings.extraction_cap(["trace2skill"]),
                                                 "test": settings.test_tokens})
            if any(h.get("model") != settings.model for h in health.values()):
                raise RuntimeError("Unexpected endpoint model")
            save(out / "SERVICE_HEALTH.json", health)
        model = RecordedModel(out, settings, counter, transport, actual=not args.prepare, endpoints=endpoints)
        source = out / "provenance"
        data = source / "order_data"
        save(data / "suite.json", (DATA_DIR / "suite.json").read_bytes())
        for store in stores:
            shutil.copytree(DATA_DIR / "instances" / store, data / "instances" / store)
            shutil.copytree(TRACES / store / "training20", source / "traces" / store / "training20")
        adapter = CheckoutEvidence(profile, source / "traces")
        questions = {}
        checks = []
        for name, prompt in adapter.profile.items():
            if re.search(r"[\u3400-\u9fff]", prompt):
                raise ValueError("Unexpected CJK text in English prompt " + name)
        for store in stores:
            questions[store] = [json.loads(line)["id"] for line in
                                (data / "instances" / store / "public/test12.jsonl").read_bytes().splitlines()]
            if len(set(questions[store])) != 12:
                raise ValueError("Expected 12 distinct checkout tests")
            for row in adapter.training(store):
                msg = adapter.analysis_messages(row)
                checks.append(model.preflight(msg, settings.trace_budget("analysis/" + row["id"])))
            for case in questions[store]:
                observation = OrderEnvironment(store, case, data_dir=data).observation()
                msgs = checkout_messages(observation, kind="skill", reference=adapter.seed())
                checks.append(model.preflight(msgs, settings.test_tokens))
        save(out / "PREFLIGHT.json", {"static_requests": len(checks), "passed": True,
                                      "max_fixed_input": max(c["input_tokens"] for c in checks),
                                      "dynamic_requests_checked": "RecordedModel.preflight on every model call"})
        save(out / "manifest.json", {"model": settings.model, "settings": asdict(settings), "endpoints": endpoints,
                                     "algorithm": "pinned upstream CombinedParallelSkillEvolver",
                                     "max_extraction_calls_per_store": 200,
                                     "upstream": subprocess.check_output(["git", "-C", str(UPSTREAM),
                                                                          "rev-parse", "HEAD"], text=True).strip(),
                                     "instances": stores, "training_source": str(TRACES)})
        if args.prepare:
            summary["status"] = "prepared"
            save(out / "summary.json", summary)
            return
        for store in stores:
            folder = out / "instances" / store
            summary.update(status="running", instance=store, phase="extraction")
            save(out / "summary.json", summary)
            try:
                skill = extractor.extract(adapter, store, folder / "trace2skill", model)
            except (IncompleteSkill, ContextLimit) as exc:
                save(folder / "FAILURE.json", {"stage": "extraction", "type": type(exc).__name__, "message": str(exc)})
                summary["failed_instances"].append(store)
                save(out / "summary.json", summary)
                continue
            save(folder / "SKILL.md", skill)
            save(folder / "FROZEN.json", {"sha256": hashlib.sha256(skill.encode("utf-8")).hexdigest()})
            for case in questions[store]:
                summary.update(phase="test", case=case)
                save(out / "summary.json", summary)
                episode = OrderEnvironment(store, case, data_dir=data)
                msgs = checkout_messages(episode.observation(), kind="skill", reference=skill)
                result = model.generate(msgs, settings.test_tokens, {"condition": "trace2skill", "instance": store,
                                        "phase": "test", "case": case, "endpoint": "test"})
                grade = score_submission(episode, result)
                correct = grade["correct"]
                save(folder / "cases" / case / "score.json", {"case": case, "correct": correct,
                     "predicted": grade["predicted"], "invalid": not grade["valid"]})
                summary["completed"] += 1
                summary["correct"] += int(correct)
                save(out / "summary.json", summary)
        summary.update(status="complete_with_failures" if summary["failed_instances"] else "complete",
                       model_calls=len(model.calls))
        save(out / "summary.json", summary)
    except BaseException:
        save(out / "failure.txt", traceback.format_exc())
        summary.update(status="failed")
        save(out / "summary.json", summary)
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instances", nargs="+")
    parser.add_argument("--gpu", type=int)
    parser.add_argument("--endpoint")
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args())

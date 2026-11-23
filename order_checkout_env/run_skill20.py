"""Frozen one-trajectory Qwen skills, their concatenation, and single-call Qwen merge for orders."""
import argparse
import hashlib
import json
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from order_checkout_env.environment import DATA_DIR, OrderEnvironment, list_instances
from order_checkout_env.public_structure import with_public_structure
from order_checkout_env.mail_style import checkout_messages, score_submission
from skill_experiments.model import HttpTransport, RecordedModel, Settings, save
from skill_experiments.bool_protocol import SKILL_SCHEMA, SKILL_SOURCE, skill_trajectory
from skill_experiments.pipeline import concatenate
from skill_experiments.qwen_merge20 import PROMPT as MERGE_PROMPT, merge_input
from skill_experiments.tokenization import input_tokens

BASE = Path(__file__).resolve().parents[1]
REPLAYS = DATA_DIR / "instances"
SETTINGS = Settings(timeout=7200)
SINGLE_SCOPE = "This call contains exactly one training trajectory. Write only the partial skill supported by that trajectory. An observed combination and its correctness feedback do not establish which individual fact was decisive. Cite the trajectory ID. Do not refer to other trajectories."
INDUCTION = """Learn a reusable checkout-promotion skill from the supplied training trajectory for one store.
A true observation.correct confirms the submitted option for the observed order. A false value excludes only that option for this order and leaves the actual outcome unknown. Preserve the synthetic replay provenance.
Use order facts and the recorded feedback. Distinguish an observation from an inferred decision condition, and state relevant uncertainty. Avoid assuming a generic promotion policy or inventing rules for other orders.
Write one concise, actionable Markdown skill in English for an agent handling future orders at the same store. Preserve the observed facts, the submitted option, and the feedback needed to use the evidence."""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def history(store):
    folder = REPLAYS / store / "training20"
    body = (folder / "trajectories.jsonl").read_bytes()
    assert digest(body) == load(folder / "LABEL_CONTRACT.json")["trajectory_sha256"]
    rows = [json.loads(line) for line in body.splitlines()]
    assert [r["id"] for r in rows] == [f"H{n:02}" for n in range(1, 21)]
    assert sum(r["task_success"] for r in rows) == 10
    return [skill_trajectory("OD", row) for row in rows]


def induction_messages(rows):
    if len(rows) == 1:
        instruction = INDUCTION
        scope = SINGLE_SCOPE
    elif len(rows) == 20:
        instruction = INDUCTION.replace("training trajectory", "training trajectories")
        scope = (BASE / "email_classification_env/prompts/mail_mixed_english_v4_trace2skill/qwen_all20_scope.txt").read_text(encoding="utf-8")
    else:
        raise ValueError("Select one trajectory or all twenty from the same store.")
    records = [skill_trajectory("OD", row) if "synthetic" in row else row for row in rows]
    return with_public_structure([
        {"role": "system", "content": instruction + "\n" + scope},
        {"role": "user", "content": SKILL_SOURCE + "\n" + "\n".join(json.dumps(row, ensure_ascii=False) for row in records)},
    ])


def single_messages(trace):
    return induction_messages([trace])


def questions(store):
    return [json.loads(l)["id"] for l in (DATA_DIR / "instances" / store / "public/test12.jsonl").read_bytes().splitlines()]


def episode_messages(ep, skill):
    return checkout_messages(ep.observation(), kind="skill", reference=skill)


def frozen_skills(folder, store):
    seeds = folder / "seeds"
    frozen = load(seeds / "FROZEN.json")
    if frozen.get("skill_schema") != SKILL_SCHEMA:
        raise ValueError("Frozen seeds use a different Boolean skill trajectory format.")
    pairs = []
    for row in history(store):
        hid = row["id"]
        body = (seeds / (hid + ".md")).read_bytes()
        assert digest(body) == frozen["sha256"][hid]
        pairs.append((hid, body.decode()))
    return pairs


def merge_messages(store, pairs):
    # Delegate prompt formatting and frozen text verification to the original merge20 implementation.
    key = "order_checkout/" + store
    with TemporaryDirectory() as tmp:
        prepared = Path(tmp)
        base = prepared / "groups" / key / "originals"
        sha = {}
        for hid, skill in pairs:
            path = base / (hid + ".md")
            save(path, skill)
            sha[path.relative_to(prepared).as_posix()] = digest(skill.encode())
        group = {"instance": store, "environment": "order_checkout", "key": key,
                 "group_path": "groups/" + key, "skill_count": 20}
        messages, _ = merge_input(prepared, sha, group, MERGE_PROMPT.read_text(encoding="utf-8"))
    return with_public_structure(messages)


def run_stage(run, store, stage, endpoint, counter):
    import fcntl
    folder = run / "instances" / store
    dest = folder / {"seeds": "seeds", "twenty": "qwen_twenty", "merge": "qwen_merge20"}[stage]
    dest.mkdir(parents=True, exist_ok=True)
    with (dest / "stage.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        done = dest / ("FROZEN.json" if stage == "seeds" else "METRICS.json")
        previous = dest / "RUN.json"
        if previous.is_file() and load(previous).get("skill_schema") != SKILL_SCHEMA:
            raise ValueError("Select a fresh run directory for the new Boolean skill trajectory format.")
        if done.is_file():
            return
        eps = {k: endpoint for k in ("test", "extraction")}
        http = HttpTransport(eps, SETTINGS)
        phases = {"seeds": {"extraction": SETTINGS.individual_tokens},
                  "merge": {"extraction": SETTINGS.extraction_tokens, "test": SETTINGS.test_tokens},
                  "twenty": {"test": SETTINGS.test_tokens}}[stage]
        http.check(phases, phases)
        save(dest / "RUN.json", {"stage":stage, "skill_schema":SKILL_SCHEMA, "store":store, "endpoint":endpoint, "settings":asdict(SETTINGS),
             "replays":str(REPLAYS / store), "replays_sha256":digest((REPLAYS / store / "training20/trajectories.jsonl").read_bytes()),
             "source_sha256":digest(Path(__file__).read_bytes()), "merge_prompt_sha256":digest(MERGE_PROMPT.read_bytes())})
        def generate(name, messages, budget, lane, phase):
            work = dest / "generations" / name
            model = RecordedModel(work, SETTINGS, counter, http, actual=True, endpoints=eps)
            return model.generate(messages, budget, {"endpoint":lane, "phase":phase, "instance":store, "condition":stage, "id":name})
        try:
            if stage == "seeds":
                hashes = {}
                for row in history(store):
                    hid = row["id"]
                    path = dest / (hid + ".md")
                    if not path.exists():
                        g = generate(hid, single_messages(row), SETTINGS.individual_tokens, "extraction", "induction/" + hid)
                        save(path, g.skill())
                    body = path.read_bytes()
                    assert body.strip() and body == (dest / "generations" / hid / "calls/000001/final.txt").read_bytes()
                    hashes[hid] = digest(body)
                    save(dest / "progress.json", {"complete":len(hashes), "planned":20})
                save(done, {"sha256":hashes, "skill_schema":SKILL_SCHEMA, "instance":store, "manual_edits":False, "independent_calls":20})
                return
            pairs = frozen_skills(folder, store)
            path = dest / "SKILL.md"
            if not path.is_file():
                if stage == "merge":
                    g = generate("merge", merge_messages(store, pairs), SETTINGS.extraction_tokens, "extraction", "merge")
                    skill = g.skill()
                else:
                    skill = concatenate(pairs)
                save(path, skill)
            skill = path.read_bytes().decode()
            if stage == "merge":
                assert skill.encode() == (dest / "generations/merge/calls/000001/final.txt").read_bytes()
            else:
                assert skill == concatenate(pairs)
            save(dest / "FROZEN.json", {"sha256":digest(skill.encode()), "source_skills":{k:digest(v.encode()) for k,v in pairs}})
            results = []
            for case in questions(store):
                file = dest / "cases" / case / "RESULT.json"
                if not file.exists():
                    ep = OrderEnvironment(store, case)
                    g = generate(case, episode_messages(ep, skill), SETTINGS.test_tokens, "test", "test")
                    grade = score_submission(ep, g)
                    save(file, {"id": case, "predicted": grade["predicted"], "success": grade["correct"],
                                "invalid": not grade["valid"]})
                results.append(load(file))
                stats = {"correct":sum(r["success"] for r in results), "total":len(results), "planned":12,
                         "invalid":sum(r["invalid"] for r in results)}
                stats["accuracy"] = stats["correct"]/stats["total"]
                save(dest / "progress.json", stats)
            save(done, {**stats, "status":"complete"})
        except Exception as exc:
            save(dest / "FAILED.json", {"error":repr(exc)})
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path)
    parser.add_argument("--store", choices=list_instances())
    parser.add_argument("--endpoint", type=Path)
    parser.add_argument("--stage", choices=["seeds", "twenty", "merge", "all"])
    parser.add_argument("--preflight", action="store_true")
    args = parser.parse_args()
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(BASE / "storage/models/Qwen3-4B", local_files_only=True)
    counter = lambda messages:input_tokens(tok, messages)
    if args.preflight:
        model = RecordedModel(Path("."), SETTINGS, counter, None)
        checked = []
        for store in list_instances():
            hs = history(store)
            checked.extend(model.preflight(single_messages(r), SETTINGS.individual_tokens) for r in hs)
            pairs = [(r["id"], "Example English skill.") for r in hs]
            model.preflight(merge_messages(store, pairs), SETTINGS.extraction_tokens)
            for case in questions(store):
                model.preflight(episode_messages(OrderEnvironment(store, case), concatenate(pairs)), SETTINGS.test_tokens)
        print(json.dumps({"english_inductions":len(checked), "english_merge_templates":12,
                          "english_test_templates":144, "max_induction_input_tokens":max(x["input_tokens"] for x in checked)}))
        return
    if None in (args.run, args.store, args.endpoint, args.stage):
        parser.error("--run, --store, --endpoint and --stage are required for actual execution")
    for stage in (["seeds", "twenty", "merge"] if args.stage == "all" else [args.stage]):
        run_stage(args.run, args.store, stage, load(args.endpoint), counter)


if __name__ == "__main__":
    main()

"""Replay the recorded grouped ledger baseline using only the standard library."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from .grouped import GroupedSuite


BASELINE = Path(__file__).resolve().parent / "baselines" / "qwen3_4b_v10"


def transcript_hash(turns):
    canonical = json.dumps(turns, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return sha256(canonical.encode("ascii")).hexdigest()


def replay():
    suite = GroupedSuite()
    expected = json.loads((BASELINE / "summary.json").read_bytes())
    manifest = json.loads((BASELINE / "manifest.json").read_bytes())
    for filename, digest in manifest["fixture_hashes"].items():
        if sha256((Path(__file__).parent / filename).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Fixture checksum mismatch for {filename}")

    questions = {(w, q["id"]): q for w in suite.instances() for q in suite.questions(w)}
    pending = {(world, case, arm) for world, case in questions for arm in ("direct", "given_rules")}
    scores = {(world, arm): Counter() for world, _, arm in pending}
    with (BASELINE / "episodes.jsonl").open(encoding="utf-8") as records:
        for line in records:
            rec = json.loads(line)
            world, case, arm = rec["instance"], rec["case"], rec["condition"]
            pending.remove((world, case, arm))
            ep = suite.session(world, questions[world, case])
            ref = ("rules", suite.reference(world, "workshop")) if arm == "given_rules" else ()
            messages = ep.messages(*ref)
            turns = []
            for action in rec["turns"]:
                if ep.done:
                    raise ValueError(f"Extra action after terminal state in {world}/{case}/{arm}")
                transition = ep.step(action["final"], usable=action["usable"])
                turns.append((list(messages), transition))
                messages.extend([
                    {"role": "assistant", "content": action["final"]},
                    {"role": "user", "content": ep.observation_message(transition["observation"])},
                ])
            if not ep.done or transcript_hash(turns) != rec["transcript_sha256"] or ep.grade() != rec["grade"]:
                raise ValueError(f"Transcript or terminal grade mismatch in {world}/{case}/{arm}")
            grade = ep.grade()
            scores[world, arm].update(total=1, successful=grade["task_success"],
                                      optimal=grade["success_and_optimal"], model_calls=len(turns))

    if pending:
        raise ValueError(f"Missing episodes: {sorted(pending)}")
    rows = {world: {arm: dict(scores[world, arm]) for arm in ("direct", "given_rules")}
            for world in suite.instances()}
    totals = {}
    for arm in ("direct", "given_rules"):
        combined = Counter()
        for world in suite.instances():
            combined.update(scores[world, arm])
        totals[arm] = dict(combined)
    if {"instances": rows, "totals": totals, "replay_verified": True} != expected:
        raise ValueError("Replayed scores differ from the published summary")
    return totals


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))

"""Render checkout prompts and validate frozen references."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

import hashlib
import json
from .environment import CONDITIONS, DATA_DIR, OrderEnvironment, list_instances, training_trajectories
from .mail_style import checkout_messages


def read(path):
    return json.loads(path.read_bytes())


def question_ids(store):
    records = (DATA_DIR / "instances" / store / "public/test12.jsonl").read_bytes().splitlines()
    return [json.loads(line)["id"] for line in records]


def baseline_messages(episode, condition, store, traces):
    observation = episode.observation()
    public = {key: observation[key] for key in ("task", "order", "options")}
    if condition == "given_rules":
        from skill_experiments.bool_protocol import condition_text, policy_text
        policy = observation["rules"]
        rules = [(condition_text(row["condition"].split("|")), row["label"]) for row in policy["rules"]]
        return checkout_messages(public, kind="rules", reference=policy_text(rules, policy["default"]))
    if condition == "direct":
        return checkout_messages(public)
    if condition != "direct20":
        raise ValueError(f"Unknown baseline condition: {condition}")
    folder = traces / "instances" / store / "training20"
    records = training_trajectories(folder)
    return checkout_messages(public, kind="experiences", reference=records)


def reference(args, episode, store, case):
    if args.condition in ("seed_only", "skillrefiner"):
        from .run_trace2skill import CheckoutEvidence, PROFILE
        from skill_experiments.skillrefiner import PROTOCOL as refiner_protocol, QWEN_CONTEXT_V4, load_skill
        adapter = CheckoutEvidence(PROFILE, DATA_DIR / "instances")
        if args.condition == "seed_only":
            return "skill", adapter.seed()
        expected = (QWEN_CONTEXT_V4, refiner_protocol) if args.show else refiner_protocol
        return "skill", load_skill(args.source / "instances" / store, adapter, store,
                                  require_actual=not args.show, expected_protocol=expected)
    if args.skill_file:
        path = args.skill_file
    elif args.condition == "skillpyramid":
        path = args.source / "pyramid/instances" / store / "cases" / case / "TASK_SKILL.md"
    elif args.condition == "trace2skill":
        locations = args.trace2skill_root or [args.source / "trace2skill"]
        matches = [loc / "instances" / store / "SKILL.md" for loc in locations]
        available = [p for p in matches if p.is_file()]
        if len(available) != 1:
            raise ValueError(f"Expected one frozen Trace2Skill for {store}, found {len(available)} in {locations}")
        path = available[0]
    else:
        path = args.source / "skills/instances" / store / args.condition / "SKILL.md"
    raw = path.read_bytes()
    if not args.skill_file and args.condition != "skillpyramid":
        if read(path.with_name("FROZEN.json"))["sha256"] != hashlib.sha256(raw).hexdigest():
            raise ValueError(f"Frozen skill checksum mismatch at {path}")
    if not raw.strip():
        raise ValueError(f"Empty skill at {path}")
    return "skill", raw.decode("utf-8")


def cases(args):
    for store in ([args.store] if args.store else list_instances()):
        for case in ([args.case] if args.case else question_ids(store)):
            mode = "given_rules" if args.condition == "given_rules" else "direct"
            ep = OrderEnvironment(store, case, mode)
            if args.condition in CONDITIONS:
                yield store, case, ep, baseline_messages(ep, args.condition, store, args.traces)
                continue
            observation = ep.observation()
            public = {key: observation[key] for key in ("task", "order", "options")}
            kind, content = reference(args, ep, store, case)
            yield store, case, ep, checkout_messages(public, kind=kind, reference=content)

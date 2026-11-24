"""Explore Queue Editor histories, play a goal episode or predict a single press."""
import argparse
import json
import sys

from .public import INSTANCES, LEARNING, PredictionSession, get_record, load_public, public_context, strict_json


def emit(value):
    print(json.dumps(value), flush=True)


def play(instance, history):
    from .engine import GoalEpisode, load_rules

    game = GoalEpisode(load_rules(instance), history["initial"], history["goal"], history["budget"])
    observation = game.observation()
    emit({**public_context(instance), "instruction": 'Reach the exact goal. Submit one key per line, e.g. {"key":"K2"}.',
          "instance_id": instance, "id": history["id"], **observation})
    while not observation["terminal"]:
        line = sys.stdin.readline()
        if not line:
            raise ValueError("Input ended before the goal episode finished")
        action = strict_json(line)
        if not isinstance(action, dict) or set(action) != {"key"}:
            raise ValueError("Expected an object with one key name")
        observation = game.press(action["key"])
        emit(observation)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("instances", help="List available instances")
    for name in ("histories", "play", "show", "serve", "score"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--instance", choices=INSTANCES, default="Q01")
        if name in ("histories", "play"):
            cmd.add_argument("--id", required=name == "play")
        elif name in ("show", "serve"):
            cmd.add_argument("--case", required=True)
            cmd.add_argument("--condition", choices=("direct", "given_rules"), default="direct")
        else:
            cmd.add_argument("--predictions", required=True)
    args = parser.parse_args()
    try:
        if args.command == "instances":
            emit({"instances": INSTANCES})
        elif args.command in ("histories", "play"):
            rows = load_public(args.instance, "histories.json")
            if args.command == "play":
                play(args.instance, get_record(rows, args.id))
            else:
                emit({**public_context(args.instance), "instruction": LEARNING, "instance_id": args.instance,
                      "histories": [get_record(rows, args.id)] if args.id else rows})
        elif args.command in ("show", "serve"):
            q = get_record(load_public(args.instance, "questions.json"), args.case)
            session = PredictionSession(q)
            prompt = session.initial()
            if args.condition == "given_rules":
                from .engine import given_rules_context
                prompt.update(given_rules_context(args.instance))
            emit(prompt)
            if args.command == "serve":
                emit(session.submit(sys.stdin.readline()))
        else:
            from .scoring import score
            with open(args.predictions, encoding="utf-8") as stream:
                emit(score(stream, args.instance))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()

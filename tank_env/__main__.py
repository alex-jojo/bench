"""Explore goal-directed histories or run one-step tank predictions."""
import argparse
import json
import sys

from .public import INSTANCES, PROTOCOL, PredictionSession, get_record, load_public, strict_json


def emit(value):
    print(json.dumps(value), flush=True)


def play(history, instance="TK01"):
    from .engine import GoalEpisode, load_rules

    episode = GoalEpisode(load_rules(instance), history["initial"], history["goal"], history["budget"])
    observation = episode.observation()
    emit({"protocol": PROTOCOL, "instruction": 'Open one valve per line, e.g. {"valve":"V1"}. '
          "Reach the goal within the action budget.", **observation})
    while not observation["terminal"]:
        line = sys.stdin.readline()
        if not line:
            raise ValueError("Input ended before the goal episode finished")
        action = strict_json(line)
        if not isinstance(action, dict) or set(action) != {"valve"} or not isinstance(action["valve"], str):
            raise ValueError("Expected a JSON object with one valve name")
        observation = episode.open(action["valve"])
        emit(observation)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("instances", help="List the published test instances")
    history = sub.add_parser("histories", help="Show the public learning pack")
    history.add_argument("--id", help="Show a single history")
    train = sub.add_parser("play", help="Interact with a published training goal")
    train.add_argument("--id", required=True)
    for command in (history, train):
        command.add_argument("--instance", choices=INSTANCES, default="TK01")
    for name in ("show", "serve"):
        test = sub.add_parser(name)
        test.add_argument("--instance", choices=INSTANCES, default="TK01")
        test.add_argument("--case", required=True)
        test.add_argument("--condition", choices=("direct", "given_rules"), default="direct")
    grade = sub.add_parser("score", help="Grade a JSONL file offline")
    grade.add_argument("--instance", choices=INSTANCES, default="TK01")
    grade.add_argument("--predictions", required=True)
    args = parser.parse_args()
    try:
        if args.command == "instances":
            emit({"instances": INSTANCES})
        elif args.command in ("histories", "play"):
            rows = load_public("histories.json", args.instance)
            if args.command == "play":
                play(get_record(rows, args.id), args.instance)
            else:
                emit({"protocol": PROTOCOL, "instruction":
                      "Infer how each valve changes the water levels from the "
                      "recorded transitions. A history earns 1 for reaching its goal and "
                      "0 for exhausting its budget. Both outcomes provide transition evidence.",
                      "histories": [get_record(rows, args.id)] if args.id else rows})
        elif args.command in ("show", "serve"):
            session = PredictionSession(get_record(load_public("questions.json", args.instance), args.case))
            emit(session.initial(args.condition))
            if args.command == "serve":
                emit(session.submit(sys.stdin.readline()))
        else:
            from .scoring import score
            with open(args.predictions, encoding="utf-8") as stream:
                emit(score(stream, args.instance))
    except (ValueError, OSError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()

"""Grade the submitted track map separately from whole-response format compliance."""
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from state_transition_protocol import is_prediction, strict_json
from .build_histories import TRACKS


def parse_map(content):
    try:
        submission = strict_json(content)
    except (ValueError, TypeError):
        return None
    if not is_prediction(submission):
        return None
    values = submission["next_state"]
    if not isinstance(values, list) or not all(isinstance(v, str) and len(v) == 2 for v in values):
        return None
    tracks = sorted("".join(sorted(v)) for v in values)
    if len(set(tracks)) != len(tracks) or not set(tracks).issubset(TRACKS):
        return None
    return tracks


FENCE = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.I | re.S)
FINAL_MAP = re.compile(
    r"\b(?:final (?:answer|(?:track )?map)|resulting (?:track )?map|"
    r"track map after (?:the|this) (?:button )?press)\b\s*(?:is\b\s*)?[:=]?\s*",
    re.I,
)


def submitted_map(content):
    """Read a prediction object occupying the full answer span, optionally fenced."""
    fenced = FENCE.fullmatch(content.strip())
    return parse_map(fenced[1] if fenced else content)


def grade(content, expected):
    strict = parse_map(content)
    semantic = strict
    if semantic is None and isinstance(content, str):
        # Only inspect the answer channel after any completed thinking section.
        answer = content.rsplit("</think>", 1)[-1]
        if "<think>" not in answer:
            semantic = submitted_map(answer)
            if semantic is None:
                labels = list(FINAL_MAP.finditer(answer))
                if labels:
                    semantic = submitted_map(answer[labels[-1].end():])
    gold = sorted(expected)
    return dict(strict_prediction=strict, semantic_prediction=semantic,
                format_valid=strict is not None, strict_correct=strict == gold,
                semantic_correct=semantic == gold)


def rescore(directory):
    rows = []
    totals = defaultdict(Counter)
    groups = defaultdict(lambda: defaultdict(list))
    for line in (directory / "scored.jsonl").read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        condition = record["condition"]
        result = grade(record["content"], record["expected"])
        fields = {k: record[k] for k in ("instance", "id", "stimulus", "condition", "finish_reason") if k in record}
        rows.append({**fields, **result})
        totals[condition].update(items=1, format_valid=int(result["format_valid"]),
                                 strict_correct=int(result["strict_correct"]),
                                 semantic_correct=int(result["semantic_correct"]),
                                 semantic_unparsed=int(result["semantic_prediction"] is None))
        if "stimulus" in record:
            groups[condition][record["stimulus"]].append(result["semantic_correct"])
    for condition, values in totals.items():
        values["format_compliance"] = values["format_valid"] / values["items"]
        values["strict_accuracy"] = values["strict_correct"] / values["items"]
        values["semantic_accuracy"] = values["semantic_correct"] / values["items"]
        if condition in groups:
            values["groups"] = len(groups[condition])
            values["groups_semantic_all_correct"] = sum(all(g) for g in groups[condition].values())
    (directory / "answer_metrics.json").write_text(json.dumps(totals, indent=2) + "\n", encoding="utf-8")
    (directory / "answer_grades.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    rescore(parser.parse_args().directory)

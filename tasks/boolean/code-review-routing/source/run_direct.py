"""Run the 144 mixed-suite direct cases with the bench's recorded Qwen client."""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path

from . import episode


def prepare_cases():
    root = episode.DATA.with_name("data12_mixed")
    cases = []
    for repo in episode.FULL_REPOSITORIES:
        rows = episode.read_rows(root / repo / "public/test12.jsonl")
        if len(rows) != 12 or len({row["id"] for row in rows}) != 12:
            raise ValueError(f"Expected twelve distinct cases for {repo}")
        for row in rows:
            messages = episode.mixed_messages(repo, row["id"], "direct", profile="public-structure")
            system, user = messages
            visible = json.loads(user["content"].removeprefix("Initial Observation:\n"))
            expected = {key: row[key] for key in ("task", "path", "options")}
            if (visible != expected or system["content"].count(episode.PUBLIC_STRUCTURE) != 1
                    or "<reference_context" in system["content"]):
                raise ValueError(f"Unexpected direct prompt for {repo}/{row['id']}")
            cases.append((repo, row["id"], messages))
    return cases


def main():
    from skill_experiments.__main__ import token_counter
    from skill_experiments.model import HttpTransport, RecordedModel, Settings, save

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bench", type=Path, required=True)
    parser.add_argument("--endpoint", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    config = json.loads((args.bench / "experiments/skill_experiments/configs/mail_mixed.json").read_bytes())
    settings = Settings(**config["settings"])
    endpoints = {"test": json.loads(args.endpoint.read_bytes())}
    transport = HttpTransport(endpoints, settings)
    health = transport.check(["test"], {"test": settings.test_tokens})
    if health["test"]["model"] != settings.model:
        raise ValueError("Model differs from configured Qwen checkpoint.")
    count = token_counter(args.bench / "storage/models/Qwen3-4B")
    prepared = prepare_cases()
    audit = RecordedModel(args.out, settings, count, transport)
    for _, _, messages in prepared:
        audit.preflight(messages, settings.test_tokens)

    args.out.mkdir(parents=True, exist_ok=False)
    save(args.out / "manifest.json", {"suite": "CO mixed", "condition": "direct", "profile": "public-structure",
         "settings": asdict(settings), "endpoint": endpoints["test"], "health": health["test"],
         "cases": [[repo, case] for repo, case, _ in prepared],
         "episode_sha256": hashlib.sha256(Path(episode.__file__).read_bytes()).hexdigest()})
    summary = {"status": "running", "total": len(prepared), "completed": 0, "valid": 0, "correct": 0}
    save(args.out / "summary.json", summary)
    try:
        for repo, case, messages in prepared:
            dest = args.out / "episodes" / repo / case
            model = RecordedModel(dest, settings, count, transport, actual=True, endpoints=endpoints)
            output = model.generate(messages, settings.test_tokens,
                                    {"endpoint": "test", "method": "direct", "instance": repo, "case": case})
            answer = output.final if output.closed and output.finish == "stop" else ""
            score = episode.score(repo, case, answer, mixed=True)
            save(dest / "score.json", {"instance": repo, "case": case, **score})
            summary["completed"] += 1
            summary["valid"] += int(score["valid"])
            summary["correct"] += int(score["correct"])
            save(args.out / "summary.json", summary)
        summary["status"] = "complete"
    except BaseException as exc:
        summary.update(status="failed", error=repr(exc))
        raise
    finally:
        save(args.out / "summary.json", summary)


if __name__ == "__main__":
    main()

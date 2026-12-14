"""Export public OL training chats and their per-turn replay records without inference."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from .core import COMPANIES, ROOT, data_for, read_rows
from multi_select.structured_history import CHAT_FILE, structured_record
from .transcript import CHAT_VERSION, HISTORY_VERSION


def turns(row):
    """Reconstruct the exact message prefix and action at each generation boundary."""
    messages = row["messages"]
    for number, step in enumerate(row["steps"], 1):
        end = 2 * number
        action = messages[end]
        if action["role"] != "assistant" or json.loads(action["content"]) != step["action"]:
            raise ValueError(f"Action mismatch in {row['id']} on turn {number}")
        event = dict(step["observation"])
        reward = event.pop("reward")
        yield {"request": {"messages": messages[:end]},
               "response": {"choices": [{"text": action["content"]}]},
               "event": event, "reward": reward, "points": step["points"]}


def export(path):
    with ZipFile(path, "x", compression=ZIP_DEFLATED) as archive:
        archive.write(ROOT / "recover.py", "recover.py")
        for company in COMPANIES:
            source = data_for(company) / "public/training/trajectories.jsonl"
            archive.writestr(f"{company}/trajectories.jsonl", source.read_text(encoding="utf-8"))
            chats = source.with_name(CHAT_FILE)
            archive.write(chats, f"{company}/{CHAT_FILE}")
            results = []
            for record, row in zip(read_rows(source), read_rows(chats), strict=True):
                if record != structured_record(company, row):
                    raise ValueError(f"Training record differs from replay for {company}/{row['id']}")
                rid = row["id"]
                replay = "".join(json.dumps(turn, ensure_ascii=False) + "\n" for turn in turns(row))
                archive.writestr(f"{company}/replays/{rid}.jsonl", replay)
                results.append({"id": rid, "calls": len(row["steps"]), "process_points": row["process_points"],
                                "task_success": row["task_success"]})
            summary = {"company": company, "history_format": HISTORY_VERSION, "replay_format": CHAT_VERSION,
                       "source": "scripted_environment_replay", "episodes": results}
            archive.writestr(f"{company}/replays/RESULTS.json", json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New ZIP file for the public training set")
    export(parser.parse_args().destination)

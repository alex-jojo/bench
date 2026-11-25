"""Read a frozen instance. Only the given-rules condition needs the private policy."""
import json
from pathlib import Path

from skill_experiments.induction_prompts import induction_system
from .core import clauses


PACKAGE = Path(__file__).resolve().parent
DEFAULT_DATA = PACKAGE / "data" / "GB01"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def questions(root):
    return rows(root / "public/test/questions.jsonl")


def histories(root):
    return rows(root / "public/training/trajectories.jsonl")


def question(root, ident):
    for entry in questions(root):
        if entry["id"] == ident:
            return entry["initial"]
    raise ValueError(f"Unknown case: {ident}")


def prompt(name):
    return (PACKAGE / "prompts" / (name + ".txt")).read_text(encoding="utf-8").strip()


def compact(value):
    return json.dumps(value, ensure_ascii=True, separators=(",", ":"))


def format_records(records):
    return (prompt("training_rewards") + "\n\n<recorded_experience>\n"
            + "\n".join(map(compact, records)) + "\n</recorded_experience>")


def format_rules(policy):
    rules = []
    for item, predicate in policy.items():
        if predicate is None:
            condition = "never"
        elif not predicate:
            condition = "always"
        else:
            alternatives = [" and ".join(f"{key}={str(value).lower()}" for key, value in group.items())
                            for group in clauses(predicate)]
            condition = "when " + " or ".join(alternatives)
        rules.append(f"- {item}: {condition}")
    return "Complete packing policy for this store:\n" + "\n".join(rules)


def execution_messages(root, ident, condition="direct", skill=None):
    system = prompt("execution") + "\n\n" + prompt("interface")
    if condition == "direct20":
        system += "\n\nReference trajectories from this store:\n" + format_records(histories(root))
    elif condition == "given_rules":
        system += "\n\n" + format_rules(read_json(root / "private/policy.json"))
    elif condition == "skill":
        if not skill or not skill.strip():
            raise ValueError("The skill condition requires a nonempty skill.")
        system += "\n\n<learned_skill>\n" + skill.strip() + "\n</learned_skill>"
    elif condition != "direct":
        raise ValueError(f"Unknown condition: {condition}")
    return [{"role": "system", "content": system},
            {"role": "user", "content": "Initial Observation\n" + compact(question(root, ident))}]


def induction_messages(root, trace=None):
    records = histories(root)
    if trace is not None:
        records = [record for record in records if record["id"] == trace]
        if len(records) != 1:
            raise ValueError(f"Unknown or duplicate trajectory: {trace}")
    public = ("Describe the inclusion evidence for each shelf item and a packing and sealing procedure. "
              "A successful pack call confirms placement. Its reward separately labels the step. "
              "A correctly sealed box establishes the exact contents for that profile. When a failed "
              "box differs by one unit from a correctly sealed box on the same profile, record that "
              "difference. Each episode starts with a fresh box.\n\n" + prompt("interface"))
    return [{"role": "system", "content": induction_system(public, single=trace is not None)},
            {"role": "user", "content": format_records(records)}]

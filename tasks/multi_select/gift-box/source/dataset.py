"""Read a frozen instance. Only the given-rules condition needs the private policy."""
import json
from pathlib import Path

from skill_experiments.execution_reference import with_reference
from skill_experiments.induction_prompts import induction_system
from .core import clauses


PACKAGE = Path(__file__).resolve().parent
DEFAULT_DATA = PACKAGE / "data" / "GB01"
OBSERVED_BOX_PROMPT = "gb-observed-box-next-action-v1"
PACKING_REMINDER = (
    "Choose the next action from the current box contents. An item enters the box only after a successful pack call. "
    "If a required item is missing, call pack for one missing item and wait for the updated box. "
    "Call seal only when the observed box contains exactly one of each required item and nothing else."
)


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


def live_observation(event):
    heading = "Observation"
    if event["status"] == "open":
        heading += " (use the box below to choose your next action)"
    return heading + "\n" + compact(event)


def with_next_action(content, box):
    return (f"{content}\n\nObserved box now: {compact(box)}\n"
            "Which ONE tool call should execute now? If a required item is missing from the observed box, "
            "choose one missing item and call pack. Choose seal only when the observed box already "
            "contains exactly the required items.")


def recorded_experience(records):
    return "<recorded_experience>\n" + "\n".join(map(compact, records)) + "\n</recorded_experience>"


def format_records(records):
    return prompt("training_rewards") + "\n\n" + recorded_experience(records)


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
    from experiments.four_systems.public_rules import public_rules
    from multi_select.scenarios import gift_task
    from skill_experiments.public_rules import with_public_rules
    system = "\n\n".join((prompt("execution"), prompt("interface"), PACKING_REMINDER))
    body = gift_task(question(root, ident))
    if condition == "direct20":
        body = with_reference(body, "experiences", recorded_experience(histories(root)))
    elif condition == "given_rules":
        body = with_reference(body, "rules", format_rules(read_json(root / "private/policy.json")))
    elif condition == "skill":
        body = with_reference(body, "skill", skill)
    elif condition != "direct":
        raise ValueError(f"Unknown condition: {condition}")
    return with_public_rules([{"role": "system", "content": system}, {"role": "user", "content": body}],
                             public_rules(Path(root).name))


def induction_messages(root, trace=None):
    from multi_select import learning_rules
    records = histories(root)
    rules = learning_rules(Path(root).name, "interactive", records)
    if trace is not None:
        records = [record for record in records if record["id"] == trace]
        if len(records) != 1:
            raise ValueError(f"Unknown or duplicate trajectory: {trace}")
    public = rules + "\n\n" + prompt("induction")
    return [{"role": "system", "content": induction_system(public, single=trace is not None)},
            {"role": "user", "content": format_records(records)}]

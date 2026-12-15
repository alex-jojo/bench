"""Single-response rule-learning tasks scored by exact set equality."""
from pathlib import Path

from gift_box_env.dataset import compact, format_rules, read_json, rows
from meeting_room_env.core import DEVICES
from onboarding_letter_env.core import CATALOG
from parallel_review_env.catalog import CHECKS
from parallel_review_env.suite import applicability_rules
from skill_experiments.execution_reference import with_reference
from skill_experiments.model import json_object
from skill_experiments.history_rewards import reward_guide
from .scenarios import fact_definitions, selection_task, with_option_guidance

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[2]
DATA = {
    "GB": ROOT / "tasks/multi_select/gift-box/source/data",
    "PR": ROOT / "storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances",
    "MR": ROOT / "tasks/multi_select/meeting-room/source/data",
    "OL": ROOT / "tasks/multi_select/onboarding-letter/source/data",
}
INSTANCES = tuple(f"{prefix}{n:02d}" for prefix in DATA for n in range(1, 13))
DEFAULT_PROTOCOL = "interactive"
PROTOCOL = "selected_ids_v1"


def instance_dir(instance):
    if instance not in INSTANCES:
        raise ValueError(f"Unknown instance: {instance}")
    return DATA[instance[:2]] / instance


def profile_for_record(family, row):
    """Return the five policy attributes from a public work order or trajectory."""
    if family == "GB":
        return row["initial"]["order"]
    if family == "PR":
        return row["initial"]["application"]["profile"]
    if family == "MR":
        if "initial" in row or "messages" in row:
            from meeting_room_env.recover import booking_from_order
            request = row["initial"]["request"] if "initial" in row else row["messages"][1]["content"]
            return booking_from_order(request)
        return row["booking"]
    if family == "OL":
        if "initial" in row or "messages" in row:
            from onboarding_letter_env.recover import flags_from_order
            request = row["initial"]["request"] if "initial" in row else row["messages"][1]["content"]
            return flags_from_order(request)
        return row.get("work_order", row)["flags"]
    raise ValueError(f"Unknown multi-select family: {family}")


def question(instance, case):
    for row in rows(instance_dir(instance) / "public/test/questions.jsonl"):
        if row["id"] == case:
            break
    else:
        raise ValueError(f"Unknown case: {instance}/{case}")
    family = instance[:2]
    if family == "GB":
        catalog = row["initial"]["shelf"]
    elif family == "PR":
        catalog = {key: desc.partition(":")[0] for key, desc in CHECKS.items()}
    elif family == "MR":
        catalog = DEVICES
    else:
        catalog = {key: section["title"] for key, section in CATALOG.items()}
    return {"instance": instance, "case": case, "profile": profile_for_record(family, row), "catalog": dict(catalog)}


def histories(instance):
    records = rows(instance_dir(instance) / "public/training/trajectories.jsonl")
    if len(records) != 20 or len({r["id"] for r in records}) != 20:
        raise ValueError(f"Expected twenty distinct public training trajectories for {instance}")
    return records


def policy(instance):
    private = instance_dir(instance) / "private"
    if instance.startswith("PR"):
        return applicability_rules(read_json(private / "policy.json"))
    if instance.startswith("GB"):
        return format_rules(read_json(private / "policy.json"))
    return (private / "policy.txt").read_text(encoding="utf-8").strip()


def public_task(instance, *, for_skill_creation=False):
    template = (PACKAGE / instance[:2] / "system.txt").read_text(encoding="utf-8").strip()
    return with_option_guidance(template.replace("{{fact_definitions}}", fact_definitions(instance)),
                                for_skill_creation=for_skill_creation)


def public_rules(instance, *, for_skill_creation=False):
    return public_task(instance, for_skill_creation=for_skill_creation) + "\n\n" + reward_guide(instance)


def learning_rules(instance, protocol, records=None):
    """Public context present during single-history Qwen induction for this protocol."""
    if protocol == "interactive":
        from experiments.four_systems.public_rules import public_rules as interactive_rules
        rules = interactive_rules(instance, for_skill_creation=True)
    elif protocol == "selection":
        rules = public_rules(instance, for_skill_creation=True)
    else:
        raise ValueError(f"Unknown multi-select training protocol: {protocol}")
    if instance.startswith(("MR", "OL")):
        catalog = DEVICES if instance.startswith("MR") else {k: v["title"] for k, v in CATALOG.items()}
        return (rules + "\n\nCatalog (ID to name) " + compact(catalog) +
                "\n\nRead initial.request as the original English request. Each step contains the action, "
                "its observation with immediate reward, and cumulative points. The outcome records "
                "process_points and the separate exact grade task_success.")
    if instance.startswith("GB"):
        rows = histories(instance) if records is None else records
        shelf = rows[0]["initial"]["shelf"]
        if not shelf or any(row["initial"]["shelf"] != shelf for row in rows):
            raise ValueError(f"Inconsistent training shelf for {instance}")
        return rules + "\n\nShelf (item ID to name): " + compact(shelf)
    if instance.startswith("PR"):
        from parallel_review_env.review_prompts import historical_instructions, review_skill_observation
        rows = histories(instance) if records is None else records
        initial = review_skill_observation(historical_instructions(rows))
        return rules + "\n\nHistorical initial instructions: " + compact(initial)
    return rules


def skill_case(instance, protocol, case):
    """Keep the current case, omitting executor-only catalogs from skill creation."""
    visible = dict(case)
    if instance.startswith("PR") and protocol == "interactive":
        from parallel_review_env.review_prompts import review_skill_observation
        visible["initial_observation"] = review_skill_observation(case["initial_observation"])
    if instance.startswith(("MR", "OL")) or (protocol == "selection" and instance.startswith("PR")):
        visible.pop("catalog", None)
        visible.pop("devices", None)
    return visible


def system_message(instance, *, include_history=False):
    answer = (PACKAGE / "answer_format.txt").read_text(encoding="utf-8").strip()
    rules = public_task(instance) if instance.startswith("OL") and not include_history else public_rules(instance)
    return f"{rules}\n\n### Answer\n\n{answer}"


def messages(instance, case, condition="direct", *, skill=None):
    current = question(instance, case)
    body = selection_task(current)
    system = system_message(instance, include_history=condition == "direct20")
    if skill is not None and condition != "skill":
        raise ValueError("Use condition=skill to supply a learned skill")
    if condition == "given_rules":
        body = with_reference(body, "rules", policy(instance))
    elif condition == "skill":
        body = with_reference(body, "skill", skill)
    elif condition == "direct20":
        records = histories(instance)
        evidence = "\n".join(compact(row) for row in records)
        body = with_reference(body, "experiences", evidence)
    elif condition != "direct":
        raise ValueError(f"Unknown condition: {condition}")
    return [{"role": "system", "content": system}, {"role": "user", "content": body}]


def required_ids(instance, case):
    answer = read_json(instance_dir(instance) / "private/answers.json")[case]
    if instance.startswith("PR"):
        return {row["check_id"] for row in answer["checks"]}
    return set(answer)


def score(instance, case, response):
    catalog = question(instance, case)["catalog"]
    try:
        if not response.lstrip().startswith("{"):
            raise ValueError("Expected one JSON object")
        obj = json_object(response)
        if set(obj) != {"selected"} or not isinstance(obj["selected"], list):
            raise ValueError("Expected a single selected array")
        selected = obj["selected"]
        if any(not isinstance(key, str) or key not in catalog for key in selected):
            raise ValueError("Unknown candidate ID")
        if len(set(selected)) != len(selected):
            raise ValueError("Duplicate candidate ID")
    except ValueError as exc:
        return {"exact": False, "selected": None, "format_error": str(exc)}
    return {"exact": set(selected) == required_ids(instance, case), "selected": selected, "format_error": None}

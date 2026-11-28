"""Public interactive task instructions and feedback semantics for all four suites."""
from pathlib import Path
import re

from experiments.four_systems.action_protocol import CALL_BUDGET, STEP_INPUT, observation_protocol, tool_catalog
from multi_select.scenarios import fact_definitions
from skill_experiments.history_rewards import reward_guide

FAMILIES = {"GB": "Gift-box packing", "PR": "Supplier review",
            "MR": "Meeting-room setup", "OL": "Onboarding letter"}
NAMES = {f"{prefix}{n:02d}":name for prefix,name in FAMILIES.items() for n in range(1,13)}

PARTS = re.split(r"^## (.+)$", Path(__file__).with_name("systems.md").read_text(encoding="utf-8"), flags=re.M)
SYSTEMS = dict(zip(PARTS[1::2], (part.strip() for part in PARTS[2::2])))
assert set(NAMES.values()) == set(SYSTEMS)


def public_rules(instance, *, show_step_rewards=False, for_skill_creation=False):
    task = SYSTEMS[NAMES[instance]].replace("{{tool_catalog}}", tool_catalog(instance))
    task = task.replace("{{fact_definitions}}", fact_definitions(instance))
    guide = reward_guide(instance).removesuffix(" Live test observations hide step rewards.")
    if for_skill_creation:
        feedback = STEP_INPUT[instance[:2]].format(recovery="")
        return "\n\n".join((task, guide, feedback, "The episode allows 12 calls, including rejected calls and submission. "
                                                 "Live observations hide step rewards."))
    return "\n\n".join((task, guide, observation_protocol(instance, show_step_rewards=show_step_rewards), CALL_BUDGET))

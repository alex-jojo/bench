"""English P01 prompts with one shared state-transition learning objective."""
from __future__ import annotations

import json
import re
from pathlib import Path

from skill_experiments.induction_prompts import induction_system
from state_transition_protocol import REFERENCE_GUIDE, STATE_DEPENDENCE_HINT
from skill_experiments.execution_reference import with_reference
from .dataset import CLICK_VALUE_GUIDE, PuzzleDataset
from .session import PredictionSession

PROFILE = "english_transition_v2"
PUBLIC_RULES = (
    "Buttons with the same glyph share a transition rule. " + CLICK_VALUE_GUIDE + "\n"
    "Read cells in A B C D E F G H I order, left to right and top to bottom. "
    "Apply all changes simultaneously using the original board. Clip at board boundaries, "
    "keep every other cell unchanged, and do not trigger chained clicks. "
    "The rules apply independently of the goal and remaining clicks. "
    "A recorded attempt earns terminal reward 1 for matching its goal and 0 otherwise. "
    "There is no intermediate reward."
)
RULE_OBJECTIVE = f"""Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
{CLICK_VALUE_GUIDE}
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English."""

INDUCTION_OBJECTIVE = (RULE_OBJECTIVE.replace(CLICK_VALUE_GUIDE + "\n", "")
                       + "\nInclude a section for each glyph with supporting evidence and an application procedure.")
INDUCTION_SYSTEM = PUBLIC_RULES + "\n\n" + induction_system(INDUCTION_OBJECTIVE, single=False)

SEED = """---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.

## Learning objective

""" + RULE_OBJECTIVE + "\n"

PREDICT = """Read the complete board from "before". Click the button named in "action" once and predict the complete resulting board.
This question asks for one next state. It provides no goal board or exploration interface.
Return exactly one JSON object with the single key "next_state". Its value is a nine-character binary string, for example {"next_state":"000000000"}.
Each question has one independent submission."""
TEST_INSTRUCTION = PUBLIC_RULES + "\n" + PREDICT


def merge_context(data):
    return layout_rules(PuzzleDataset(data).layout()) + "\n\n" + RULE_GUIDE


def layout_rules(layout):
    return PUBLIC_RULES + "\n\n" + json.dumps(layout, ensure_ascii=False)


def public_context(pack):
    return {
        "instance_id": pack["instance_id"], "rows": pack["rows"], "columns": pack["columns"],
        "number_of_colors": pack["number_of_colors"], "tiles": pack["tiles"],
        "learning_task": pack["learning_task"],
        "public_protocol": (
            "Buttons with the same glyph share an unknown update rule. The board and remaining clicks "
            "are observed after each click. A submission receives terminal reward 1 when it exactly "
            f"matches the recorded goal, otherwise 0. The maximum click budget is {pack['learning_task']['click_budget']}. "
            "Each attempt records its starting budget. Exhaustion triggers an automatic goal check. No intermediate reward is provided."
        ),
    }


def render_log(pack, trace=None, *, include_context=True):
    traces = pack["trajectories"] if trace is None else [trace]
    context = {"task_context": public_context(pack), "provenance": "synthetic environment replay"} if include_context else {}
    return json.dumps({**context, "trajectories": traces}, ensure_ascii=True)


def induction_messages(data, ident=None, *, instance=None):
    data = PuzzleDataset(data, instance=instance).root
    pack = json.loads((Path(data) / "public/training/learner_pack.json").read_bytes())
    trace = None if ident is None else next(trace for trace in pack["trajectories"] if trace["id"] == ident)
    user = render_log(pack, trace, include_context=False)
    system = merge_context(data) + "\n\n" + induction_system(INDUCTION_OBJECTIVE, single=ident is not None)
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def skill_context(skill):
    return skill


RULE_GUIDE = """Find the button named in "action" in the layout and identify its glyph. If a rule table is provided, read rules[glyph].
The effect describes the complete update in words. Flip means 0 becomes 1 and 1 becomes 0.
Use clicked_update for the clicked cell. The stencil names the affected neighbors. A self stencil has no neighbors. A compound stencil such as down_right means the lower and right neighbors separately.
For each affected neighbor, use its original value and the original clicked value. Read neighbor_table_00_01_10_11 in the order (clicked, neighbor) = 00, 01, 10, 11. The entry is the neighbor's final value."""


def given_rules_instruction(instruction):
    # Frozen question packs include a sentence introducing the hidden-rule condition.
    return instruction.replace(STATE_DEPENDENCE_HINT, CLICK_VALUE_GUIDE).replace(
        "share an unknown update rule", "share the supplied update rule").replace(
        "Learn these rules from the recorded attempts.", "Use the supplied rules.")


def prediction_instruction(instruction):
    # Older packs assumed that every reader received training histories.
    instruction = instruction.replace("share an unknown update rule", "share an update rule").replace(
        " Learn these rules from the recorded attempts.", "")
    return "\n\n".join((REFERENCE_GUIDE, RULE_GUIDE, instruction))


def rule_context(data, *, instance=None):
    from .instances import PuzzleInstance
    return PuzzleInstance.from_data(data, instance=instance).complete_rules()


def initial_for(session, data, condition, *, instance=None):
    prompt = session.initial()
    prompt["instruction"] = PUBLIC_RULES + "\n\n" + prediction_instruction(prompt["instruction"])
    if condition == "given_rules":
        prompt["rules"] = rule_context(data, instance=instance)
    elif condition != "direct":
        raise ValueError(condition)
    return prompt


def messages_for(data, case, context="", *, instance=None, kind="skill"):
    initial = PredictionSession.load(data, case, instance=instance).initial()
    payload = {"question": initial["question"]}
    if isinstance(context, dict) and "reference_context" in context:
        ref = context["reference_context"]
        payload = with_reference(payload, ref["kind"], ref["content"])
    elif isinstance(context, dict):
        payload["rules"] = context
    elif context:
        payload = with_reference(payload, kind, context)
    return [{"role": "system", "content": layout_rules(initial["layout"]) + "\n\n" + prediction_instruction(PREDICT)},
            {"role": "user", "content": json.dumps(payload, ensure_ascii=True)}]


def messages_with_reference(data, case, kind, context):
    # The shared pipeline saves and hashes its reference as text for offline replay.
    if kind == "rules":
        rules = json.loads(context)
        if not isinstance(rules, dict) or not rules:
            raise ValueError("Expected a glyph rule table")
        return messages_for(data, case, rules)
    if kind == "none" and not context:
        return messages_for(data, case)
    if kind in ("experiences", "skill") and context.strip():
        return messages_for(data, case, context, kind=kind)
    raise ValueError("invalid puzzle reference context")


def context_for(data, condition, *, instance=None):
    if condition == "direct":
        return ""
    if condition == "given_rules":
        return rule_context(data, instance=instance)
    if condition == "direct20":
        return with_reference({}, "experiences", induction_messages(data, instance=instance)[1]["content"])
    raise ValueError(condition)


def adapt_evolution_prompt(text):
    if text.startswith("You are a skill editor") and "## What is a Skill" in text:
        _, rest = text.split("## What is a Skill", 1)
        text = (
            "You are a skill editor for P01 puzzle state-transition prediction. "
            "Refine the skill folder into an evidence-grounded description of the three glyph rules. "
            "Keep the skill centered on predicting the next board under those recovered rules.\n\n"
            "## What is a Skill" + rest
        )
    replacements = {
        "spreadsheet": "puzzle state-transition",
        "- **recalc.py** — helper script (protected, never modify)\n": "",
        '"Handle formulas carefully" is weak.': '"Describe the rule carefully" is weak.',
        '"Insert the formula, recalculate, then read back the result before saving" is useful.':
            '"Specify the affected cells and observed trigger conditions, then check the candidate rule against the cited transitions" is useful.',
        '"Be careful with formulas" is useless.': '"Describe the rule carefully" is useless.',
        '"Use ArrayFormula(ref=..., text=...) for array formulas in openpyxl" is useful.':
            '"Check a proposed transition rule against the recorded before/action/after triples" is useful.',
        "Agents keep forgetting recalculation -> mandatory checklist with exact command":
            "Agents omit observed cell changes -> require checking the complete predicted board against the cited observation",
        "formula-validation-patterns.md": "transition-rule-evidence.md",
        "formula-patterns.md": "transition-rule-evidence.md",
        "Validate Data Structure Before Formulas": "Validate Candidate Rules Against Observations",
        "Incorrect Formula Logic": "Incorrect State-Transition Hypothesis",
    }
    for before, after in replacements.items():
        text = text.replace(before, after)
    if re.search(r"spreadsheet|\.xlsx|openpyxl|recalc\.py|formula|worksheet|workbook", text, re.I):
        raise ValueError("unadapted spreadsheet terminology remains in an evolution prompt")
    return "# P01 learning objective\n\n" + RULE_OBJECTIVE + "\n\n" + text

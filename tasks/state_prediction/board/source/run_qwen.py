"""Render board messages with a frozen reference."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

import json
from skill_experiments.execution_reference import with_reference
from .session import PredictionSession
from .puzzle_prompts import PUBLIC_RULES, RULE_GUIDE, given_rules_instruction

NO_RULES_NOTICE = "No hidden transition rules, skill, or historical examples are provided. Use the public information in this question."

SYSTEM = (
    "Predict the complete board after one operation. Submit exactly one JSON object as requested. "
    "Do not return tool calls or multiple answers.\n"
)


def with_context(messages, context):
    system, user = messages
    instruction = PUBLIC_RULES + "\n\n" + system["content"].replace(NO_RULES_NOTICE + " ", "")
    if not context:
        return [{**system, "content": instruction}, user]
    payload = json.loads(user["content"])
    if isinstance(context, dict):
        instruction = RULE_GUIDE + "\n\n" + given_rules_instruction(instruction)
        payload["rules"] = context
    else:
        payload = with_reference(payload, "skill", context)
    return [{**system, "content": instruction}, {**user, "content": json.dumps(payload, ensure_ascii=False)}]


def messages_for(data, case, context=""):
    initial = PredictionSession.load(data, case).initial()
    payload = {"layout": initial["layout"], "question": initial["question"]}
    return with_context([{"role": "system", "content": SYSTEM + initial["instruction"]},
                         {"role": "user", "content": json.dumps(payload, ensure_ascii=False)}], context)

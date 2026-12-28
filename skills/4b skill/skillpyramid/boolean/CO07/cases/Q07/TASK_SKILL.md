# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by evaluating conditions in a specific order to assign the correct team label based on path structure.

## Possible Strategies
1. Split the path into components and check for the first matching condition.
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
3. If the path starts with `sdk/tests/`, assign `@example/quality`.
4. If any directory component is exactly `generated`, `v2`, or `models`, assign `@example/core`.
5. If none of the above, assign the default `@example/core`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h16**: Focuses on paths under `sdk/tests/payments/` and prioritizes condition a.
- **CO-co07-h14**: Uses the first true condition in the evaluation order.

## Execution Checklist
- Split the path into components.
- Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`:
  - Path: `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`
  - Directory after `sdk/tests/`: `payments` → Condition a is true.
- Assign `@example/payments` as the team.

## Cautions
- Conditions must be evaluated in order (a → b → c → d → e → default).
- Ensure the path is parsed correctly and that all conditions are checked as per the rules.
- File extensions (e.g., `.py`) do not influence team determination.
- Current observations and environment feedback always override this skill.
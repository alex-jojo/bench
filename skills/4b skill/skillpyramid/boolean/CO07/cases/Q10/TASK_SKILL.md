# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by evaluating directory structure against predefined conditions in a specific order.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, return `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, return `@example/quality`.
3. If not, check if any directory component is exactly `generated` (condition c). If true, return `@example/core`.
4. If not, check if any directory component is exactly `v2` (condition d). If true, return `@example/core`.
5. If not, check if any directory component is exactly `models` (condition e). If true, return `@example/core`.
6. If none of the above conditions are met, return the default team `@example/core`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h16**: Focuses on paths under `sdk/tests/payments/`, which this path satisfies.
- **CO-co07-h14**: Uses the first true condition in the evaluation order.

## Execution Checklist
- Split the path into components: `sdk/tests/payments/v1/custom/models/test_refund.py`.
- Check if the directory immediately after `sdk/tests/` is `payments` (yes → condition a is true).
- Use `@example/payments` as the team.

## Cautions
- Conditions must be checked in strict order (a → b → c → d → e → default).
- File extensions (e.g., `.py`) do not influence team determination.
- The path `sdk/tests/payments/v1/custom/models/test_refund.py` satisfies condition a, so no further checks are needed.
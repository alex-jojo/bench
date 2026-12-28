# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by evaluating directory structure against predefined conditions in order.

## Possible Strategies
1. Split the path into components and check conditions in order (a → b → c → d → e → default).
2. Use the first true condition to assign the team; if none are met, use the default.

## Retrieved Lessons
- **CO-co07-h16**: Paths under `sdk/tests/payments/` return `@example/payments`.
- **CO-co07-h14**: Conditions must be evaluated in strict order (a → b → c → d → e → default).
- **path-team-determination**: Directly applies the condition evaluation logic from the shared skill.

## Execution Checklist
- Split the path into components.
- Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, return `@example/payments`.
- If not, check if the path starts with `sdk/tests/` (condition b). If true, return `@example/quality`.
- If not, check if any directory component is `generated` (condition c). If true, return `@example/core`.
- If not, check if any directory component is `v2` (condition d). If true, return `@example/core`.
- If not, check if any directory component is `models` (condition e). If true, return `@example/core`.
- If none of the above, return the default team `@example/core`.

## Cautions
- Conditions must be checked in strict order; later directories named `payments` are ignored.
- File extensions (e.g., `.py`) do not influence team determination.
- The default team is only used when none of the conditions are met.

Current observations and environment feedback always override this skill.
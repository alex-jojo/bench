# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by evaluating directory and filename structure against predefined conditions.

## Possible Strategies
1. Split the file path into components.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, return `@example/payments`.
3. If not, check if the path starts with `sdk/tests/`. If true, return `@example/quality`.
4. If not, check if any directory component is exactly `generated`. If true, return `@example/core`.
5. If not, check if any directory component is exactly `v2`. If true, return `@example/core`.
6. If not, check if any directory component is exactly `models`. If true, return `@example/core`.
7. If none of the above conditions are met, return the default team `@example/core`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h16**: Uses `sdk/tests/` prefix to determine team.
- **CO-co07-h14**: Applies first true condition in evaluation order.
- **CO-co07-h01**: Leverages structured analysis for path-based team assignment.

## Execution Checklist
- Split the path into components.
- Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`). If true, return `@example/payments`.
- If not, check if the path starts with `sdk/tests/`. If true, return `@example/quality`.
- If not, check if any directory component is `generated`. If true, return `@example/core`.
- If not, check if any directory component is `v2`. If true, return `@example/core`.
- If not, check if any directory component is `models`. If true, return `@example/core`.
- If none of the above conditions are met, return `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → default).
- Avoid assuming team labels not explicitly mapped by conditions.
- File extensions (e.g., `.py`) do not influence team determination.
- Current observations and environment feedback always override this skill.
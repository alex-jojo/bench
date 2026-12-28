# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path based on directory structure and filename using a standardized evaluation logic.

## Possible Strategies
1. Split the path into components.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, return `@example/payments`.
3. If not, check if the path starts with `sdk/tests/`. If true, return `@example/quality`.
4. If not, check if any directory component is exactly `generated`. If true, return `@example/core`.
5. If not, check if any directory component is exactly `v2`. If true, return `@example/core`.
6. If not, check if any directory component is exactly `models`. If true, return `@example/core`.
7. If none of the above conditions are met, return the default team `@example/core` based on the filename ending with `.py`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h15**: Uses path-team-determination for `sdk/tests/payments/` paths.
- **CO-co07-h16**: Uses path-team-determination for `sdk/tests/payments/` paths.

## Execution Checklist
- Split the path into components.
- Check if the directory after `sdk/src/` is `payments` (condition a).
- If not, check if the path starts with `sdk/tests/` (condition b).
- If not, check for `generated` (condition c).
- If not, check for `v2` (condition d).
- If not, check for `models` (condition e).
- If none of the above, check if the filename ends with `.py` (default).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → default).
- The default applies only when all conditions fail.
- File extensions (e.g., `.py`) do not influence team determination directly.
- Always override with current environment feedback if available.
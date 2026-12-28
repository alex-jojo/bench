# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a test file path by evaluating the path against predefined conditions in order.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
2. If not, check for a directory component `generated` (condition c). If true, assign `@example/core`.
3. If not, check for a directory component `v2` (condition d). If true, assign `@example/core`.
4. If not, check for a directory component `models` (condition e). If true, assign `@example/core`.
5. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h16**: Handles paths under `sdk/tests/payments/` by delegating to the path-team-determination skill.
- **CO-co07-h15**: Handles `sdk/tests/payments/` paths by checking for `generated` or `models` components.

## Execution Checklist
- **Check if path starts with `sdk/tests/`**: If true, return `@example/quality`.
- **Else, check for `generated` directory component**: If true, return `@example/core`.
- **Else, check for `v2` directory component**: If true, return `@example/core`.
- **Else, check for `models` directory component**: If true, return `@example/core`.
- **Else, default to `@example/core`**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → default).
- File extensions (e.g., `.py`) do not influence team determination.
- Always prioritize the first true condition in the evaluation sequence.
- For paths under `sdk/tests/payments/`, use `@example/payments` if condition a is met.
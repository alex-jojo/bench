# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a test file path by analyzing its structure against predefined conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
2. If not, check if any directory component is `generated` (condition c). If true, assign `@example/core`.
3. If not, check if any directory component is `v2` (condition d). If true, assign `@example/core`.
4. If not, check if any directory component is `models` (condition e). If true, assign `@example/core`.
5. If none of the above, assign the default team `@example/core`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h16**: Handles paths under `sdk/tests/payments/` by checking for `payments` directory.
- **CO-co07-h15**: Uses `generated` or `models` directories to determine team ownership.

## Execution Checklist
- **Check path structure**: 
  - Does the path start with `sdk/tests/`? Yes → assign `@example/quality`.
  - If not, check for `generated`, `v2`, or `models` directories at any depth.
  - If none match, default to `@example/core`.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → default).
- Avoid assuming labels without explicit condition mapping.
- File extensions (e.g., `.py`) do not influence team determination.
- Current observations and environment feedback always override this skill.
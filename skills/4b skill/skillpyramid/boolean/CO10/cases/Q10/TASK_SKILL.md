# Determine Team by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating directory structure rules, prioritizing `payments` checks first.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (uses `payments-directory-check`).
2. If false, check if the path starts with `sdk/tests/` (maps to `@example/sdk-tooling`).
3. If false, check for directory components `generated`, `v2`, or `models`.
4. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co10-h14**: Prioritize `payments` directory under `sdk/src/` before checking `sdk/tests/`.
- **CO-co10-h04**: Check for `generated`, `v2`, or `models` directories if `payments` or `tests` conditions are not met.
- **CO-co10-h09**: Evaluate conditions in order: `payments`, `tests`, `generated`, `v2`, `models`, or `filename`.

## Execution Checklist
- **Check if path starts with `sdk/src/payments/`**:
  - If true, assign `@example/payments`.
- **Else, check if path starts with `sdk/tests/`**:
  - If true, assign `@example/sdk-tooling`.
- **Else, check for directory components**:
  - If `generated`, `v2`, or `models` are present, assign based on priority.
- **Else, default to `@example/core`**.

## Cautions
- Conditions are evaluated in strict order: `payments` > `tests` > `generated` > `v2` > `models`.
- File extensions (e.g., `.ts`, `.py`) do not influence team determination.
- Use the default only if none of the conditions are met.
- Always prioritize `payments` directory checks over other conditions.

Current observations and environment feedback always override this skill.
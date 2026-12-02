# determine-file-owner-by-path-rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path in the SDK repository based on directory structure and filename rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. If not, check for specific directory components (generated, v2, models) at any depth (conditions c, d, e).
3. If none apply, check if the filename ends with `.py` (condition f).
4. Default to `@example/core` if no conditions are met.

## Retrieved Lessons
- Paths in `sdk/tests/` directories are assigned to `@example/quality` (CO-co06-h04, CO-co06-h15).
- `sdk/tests/` paths not under `payments/` default to `@example/quality` (CO-co06-h15).
- `sdk/tests/` paths with `generated/`, `v2/`, or `models/` directories are assigned based on those components (CO-co06-h15).
- `.py` files override only if no other conditions apply (CO-co06-h02).

## Execution Checklist
- Split the file path into components.
- Check if the path starts with `sdk/tests/`:
  - If yes, return `@example/quality`.
- Check for directory components:
  - If `generated/`, return `@example/sdk-tooling`.
  - If `v2/`, return `@example/core`.
  - If `models/`, return `@example/core`.
- Check if the filename ends with `.py`:
  - If yes, return `@example/core` (only if no other conditions apply).
- If none of the above, return `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Ensure the path is correctly split and components are accurately analyzed.
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.
- `sdk/tests/` paths not under `payments/` default to `@example/quality`.
- Current observations and environment feedback always override this skill.
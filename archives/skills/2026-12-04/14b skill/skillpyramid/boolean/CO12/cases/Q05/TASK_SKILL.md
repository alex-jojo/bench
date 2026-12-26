# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on directory structure and filename patterns.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership based on directory depth, presence of specific subdirectories, and file extensions.

## Retrieved Lessons
- **CO-co12-h08**: Files under `sdk/tests/` with `generated`, `v2`, or `models` directories map to `@example/core`.
- **CO-co12-h19**: Presence of `generated`, `v2`, or `models` directories overrides tooling assumptions.
- **CO-co12-h05**: If `sdk/tests/payments/...` with `generated`, `v2`, or `models`, assign `@example/core`.

## Execution Checklist
1. **Check for condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes, check for `generated`, `v2`, or `models` in the path. If present, assign `@example/core`.
   - If no, proceed to next condition.

2. **Check for condition b**: Does the path start with `sdk/tests/`?
   - If yes, check for `generated`, `v2`, or `models` in the path. If present, assign `@example/core`.
   - If no `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.

3. **Check for conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes, assign `@example/core`.

4. **Default**: If none of the above, assign `@example/quality`.

## Cautions
- Strictly follow condition evaluation order.
- Default team (`@example/quality`) should only be used when all conditions fail.
- Avoid assuming team ownership based on filename content alone.

Current observations and environment feedback always override this skill.
# Code Owners Directory Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files based on directory structure rules, prioritizing conditions in the order: a > b > c > d > e > f.

## Possible Strategies
1. Check if the path contains a `v2` directory component (condition d). If true, assign to `@example/core`.
2. If `v2` is not present, check for `sdk/tests/` prefix (condition b) which assigns to `@example/quality`.
3. If neither, check for `generated` (condition c) or `models` (condition e) directories, or `.py` filename (condition f).

## Retrieved Lessons
- **CO-co08-h01**: `v2` directories always map to `@example/core` due to priority over other conditions.
- **CO-co08-h15**: `sdk/tests/` paths override other conditions but are not applicable here.
- **CO-co08-h13**: `v2` takes precedence over `models` or `generated` directories.

## Execution Checklist
- Check if `v2` exists as a directory component in the path (e.g., `sdk/src/orders/v2/...`).
- If `v2` is present, return `@example/core`.
- If not, check for `sdk/tests/` prefix (not applicable here).
- If no conditions are met, default to `@example/core` (as per feedback ruling out `@example/sdk-tooling` for this path).

## Cautions
- Ensure `v2` is a directory component, not a filename.
- Prioritize condition order strictly (a > b > c > d > e > f).
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/` to trigger `@example/payments`.
- `generated`, `v2`, and `models` can appear at any depth but are evaluated in order.

Current observations and environment feedback always override this skill.
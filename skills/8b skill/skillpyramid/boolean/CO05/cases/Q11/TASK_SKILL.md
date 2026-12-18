# File Path Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team that owns a file path based on directory structure and filename conventions.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory) first.
2. If not, check if the path starts with `sdk/tests/` (condition **b**).
3. If neither, check for presence of `generated`, `v2`, or `models` directories (conditions **c**, **d**, **e**).
4. If none match, apply the default rule (filename ends with `.py`).

## Retrieved Lessons
- **CO-co05-h10**: Paths starting with `sdk/tests/payments/` (condition **a**) map to `@example/payments`.
- **CO-co05-h17**: Paths starting with `sdk/tests/` (condition **b**) map to `@example/quality`.
- **CO-co05-h18**: Presence of `generated` (condition **c**) maps to `@example/core`.
- **CO-co05-h08**: Paths starting with `sdk/tests/` (condition **b**) may map to `@example/core` in some cases.

## Execution Checklist
- **Check condition a**: Is the directory after `sdk/tests/` or `sdk/src/` exactly `payments`?
  - If yes, label as `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`?
  - If yes, label as `@example/quality` (per CO-co05-h17).
- **Check conditions c/d/e**: Is there a `generated`, `v2`, or `models` directory at any depth?
  - If yes, label as `@example/core` (per CO-co05-h18).
- **Default**: If no conditions match, check if the filename ends with `.py` (condition **f**).

## Cautions
- Ambiguity in condition priority when multiple conditions apply (e.g., `sdk/tests/` with `generated`).
- Ensure conditions are evaluated in order (a > b > c/d/e).
- Default rule (filename ends with `.py`) may override other conditions if not properly ordered.

Current observations and environment feedback always override this skill.
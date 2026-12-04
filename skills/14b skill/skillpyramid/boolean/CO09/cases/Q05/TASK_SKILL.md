# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If neither, check if any directory component is `generated`, `v2`, or `models` AND file ends with `.py` (conditions c/d/e + f)
4. Default to `@example/core` if all conditions fail

## Retrieved Lessons
- Ordered condition evaluation with precedence hierarchy (from path-to-team-mapping-with-condition-precedence)
- Payments module condition takes precedence over all other conditions (from hierarchical-path-to-team-mapping-with-condition-precedence)
- For paths starting with `sdk/tests/`, assign to `@example/quality` unless overridden by payments module condition (from CO-co09-h03)
- Paths containing `v2` at any depth are assigned to `@example/sdk-tooling` when combined with `.py` files (from CO-co09-h05)

## Execution Checklist
1. Split path on `/` and identify filename (`refund.py`)
2. Check if directory immediately after `sdk/src/` is `payments`:
   - `sdk/src/payments/v2/...` → condition a is true → assign `@example/payments`
3. If condition a is false, check if path starts with `sdk/tests/` (condition b)
4. If condition b is false, check for any directory component matching `generated`, `v2`, or `models` AND file ends with `.py`:
   - `v2` and `models` present in path, and file ends with `.py` → condition c/d/e + f is true → assign `@example/sdk-tooling`
5. If all conditions fail, default to `@example/core`

## Cautions
- Condition a (payments module) always takes precedence over other conditions
- Later directory components named `payments` are ignored
- File content/business purpose is irrelevant to condition evaluation
- `generated`, `v2`, and `models` only trigger `@example/sdk-tooling` when combined with `.py` files and no higher conditions apply

Current observations and environment feedback always override this skill.
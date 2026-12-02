# Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on directory structure and filename patterns.

## Possible Strategies
1. Check if the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for any directory component being `generated`, `v2`, or `models` at any depth (conditions c/d/e)
4. If none match, use the filename ending with `.py` as default (condition f)

## Retrieved Lessons
- Uses prioritized conditions (a > b > c/d/e) from the condition-to-team-mapping skill
- Treats `generated`, `v2`, and `models` directories as separate conditions
- Evaluates conditions in strict order with no overlaps

## Execution Checklist
- Check if path contains `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e)
- If none match, apply default rule for `.py` files (condition f)

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e
- The filename suffix is only relevant for condition b (`.py` files under `sdk/tests/`)
- Generated directories (`generated`) and versioning directories (`v2`) are treated as separate conditions

Current observations and environment feedback always override this skill.
# File Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path structure using prioritized conditions to select the correct team from allowed labels.

## Possible Strategies
1. Check if the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
2. Verify if the path starts with `sdk/tests/` (condition b)
3. Detect presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to core team if no conditions match

## Retrieved Lessons
- Use strict condition priority: payments directory > test directory > model/generated/v2 directories > default
- The filename suffix (e.g., .py, .ts) is only relevant for condition b (test files under sdk/tests/)
- Generated directories (`generated`) and versioning directories (`v2`) are treated as separate conditions, not overlapping with payments

## Execution Checklist
- Check if path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/'
- If not, verify if path starts with 'sdk/tests/'
- If not, detect presence of 'generated', 'v2', or 'models' directories at any depth
- If none match, default to '@example/core'

## Cautions
- Conditions must be evaluated in exact order: a → b → c/d/e
- Filename extensions only matter if all directory conditions fail
- Ensure no condition overrides another by evaluating in strict priority order

Current observations and environment feedback always override this skill.
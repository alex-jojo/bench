# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its path structure using predefined conditions.

## Possible Strategies
1. Split the file path into components and evaluate conditions in order: 
   a. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
   b. If not, check if the path starts with `sdk/tests/`
   c. If not, check for presence of `generated`, `v2`, or `models` directories at any depth
   d. If none match, use the filename extension (`.py` in this case)

## Retrieved Lessons
- Prioritize `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
- `v2` and `models` directories at any depth do not override immediate parent checks
- Filename extensions are secondary to directory structure
- Use `@example/payments` when `payments` directory is directly under `sdk/src/` or `sdk/tests/`

## Execution Checklist
- Split path into components: `["sdk", "src", "payments", "v2", "custom", "models", "refund.py"]`
- Check condition a: `payments` directory is immediately after `sdk/src/` → ✅
- Apply team ownership: `@example/payments`

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- `generated`, `v2`, and `models` directories at deeper levels do not override immediate parent checks
- Filename extension (`.py`) is only used when no directory conditions are met
- Always verify against the current environment feedback

Current observations and environment feedback always override this skill.
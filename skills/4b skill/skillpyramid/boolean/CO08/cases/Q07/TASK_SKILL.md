# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and naming conventions according to the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Verify if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated` (condition c), `v2` (condition d), or `models` (condition e) directories
4. Evaluate if the filename ends with `.py` (condition f)

## Retrieved Lessons
- Priority given to condition a over other rules
- `v2` directory takes precedence over other conditions if present
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/`
- Filename checks (f) only apply if no earlier conditions are met

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/custom/codecs/refund_codec.py`
2. Check if `payments` directory is immediately after `sdk/src/` → Yes
3. Verify no higher priority conditions (b, c, d, e) are met:
   - Path does not start with `sdk/tests/`
   - No `generated`, `v2`, or `models` directories
   - Filename does not end with `.py` (but this is checked only if no earlier conditions apply)
4. Apply condition a → Team is `@example/payments`

## Cautions
- Always check directory depth for `generated`, `v2`, and `models` components
- Ensure `payments` directory is immediately after `sdk/src/` or `sdk/tests/`
- Current observations and environment feedback always override this skill
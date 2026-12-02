# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path components using repository-specific rules.

## Possible Strategies
1. Check if the path meets condition a (payments directory under sdk/src)
2. If not, check if the path starts with sdk/tests/
3. If not, check for any directory component exactly `generated`
4. If not, check for any directory component exactly `v2`
5. If not, check for any directory component exactly `models`
6. If none apply, use the default team `@example/core`

## Retrieved Lessons
- Directory analysis prioritizes `sdk/src/payments/` over other potential matches
- Conditions are evaluated in strict order
- The presence of `v2` or `models` in directory components does not override condition a

## Execution Checklist
- File path: sdk/src/payments/v2/custom/models/refund.py
- Check if directory after `sdk/src/` is `payments` (condition a)
- Since condition a is met, determine team as `@example/payments`

## Cautions
- Conditions must be evaluated in the specified order
- `sdk/src/payments/` takes precedence over other potential matches
- The default team is only used when none of the conditions are met
- The filename ending in `.py` does not affect team determination according to the rules
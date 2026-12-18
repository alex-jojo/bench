# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership to a file path based on prioritized directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) → assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` (condition b) → assign to `@example/quality`
3. If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) → assign to `@example/sdk-tooling`
4. If none match, assign to `@example/core` (default)

## Retrieved Lessons
- Prioritize condition a (payments directory) over condition b (tests prefix) when both could apply
- Check for `generated`, `v2`, or `models` directories at any depth for `@example/sdk-tooling`
- File extensions like `.py` are not used in ownership determination

## Execution Checklist
- Split the path into components: `sdk`, `tests`, `payments`, `v2`, `generated`, `models`, `test_refund.py`
- Check if the path starts with `sdk/tests/payments/` → yes
- Apply condition a: assign to `@example/payments`
- Skip subsequent conditions since a higher priority condition was matched

## Cautions
- Conditions must be evaluated in strict priority order: a > b > c/d/e
- The presence of `generated`, `v2`, or `models` directories only matters if conditions a and b are not met
- Always use the first matching condition in the prioritized order

Current observations and environment feedback always override this skill.
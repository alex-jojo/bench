# Path-to-Team Mapping with Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check if any directory component is `generated`, `v2`, or `models` AND file ends with `.py` (conditions c/d/e + f)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- From `path-to-team-mapping-with-condition-precedence`: Condition a (payments module) takes precedence over all other conditions
- From `CO-co09-h03`: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a
- From `CO-co09-h19`: Condition 3 requires all of `generated`, `v2`, and `models` with `.py` to trigger `@example/sdk-tooling`
- From `CO-co09-h05`: Paths containing `v2` at any depth are assigned to `@example/sdk-tooling`

## Execution Checklist
1. **Check condition a** (payments module):
   - Split path on `/`
   - Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
   - If true → assign `@example/payments`

2. **Check condition b** (tests path):
   - If condition a is false, check if path starts with `sdk/tests/`
   - If true → assign `@example/quality`

3. **Check conditions c/d/e + f** (generated/v2/models + .py):
   - If conditions a and b are false, check if any directory component is `generated`, `v2`, or `models` AND file ends with `.py`
   - If true → assign `@example/sdk-tooling`

4. **Default assignment**:
   - If no conditions match → assign `@example/core`

## Cautions
- Condition a always takes precedence over conditions b, c/d/e+f
- Condition b only applies when condition a is false
- Conditions c/d/e only trigger when combined with condition f (`.py` files)
- Default assignment to `@example/core` is only used when no other conditions apply

Current observations and environment feedback always override this skill.
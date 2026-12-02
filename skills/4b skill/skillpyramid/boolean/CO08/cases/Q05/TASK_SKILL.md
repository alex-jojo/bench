# Code Owner Determination by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct CODEOWNERS team for a file path based on directory and filename rules.

## Possible Strategies
Evaluate the file path against a set of prioritized conditions. If a condition is met, assign the corresponding team. Otherwise, use the default team.

## Retrieved Lessons
- **Condition a** (payments directory under sdk/src or tests) takes precedence over other conditions.
- **Condition c** (generated directory) and **condition e** (models directory) can override if they are the first true condition.
- **Condition a** is checked first, followed by **b**, then **c**, and finally the default.

## Execution Checklist
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign `@example/payments` (condition a takes precedence).
3. **Check condition c**: If any directory component is exactly `generated`, assign `@example/core`.
4. **Check condition d**: If any directory component is exactly `v2`, assign `@example/sdk-tooling` (but only if condition c is not met).
5. **Check condition e**: If any directory component is exactly `models`, assign `@example/quality` (but only if condition c is not met).
6. **Check condition f**: If the filename ends with `.py`, this is irrelevant for team assignment.

## Cautions
- Always evaluate conditions in strict order: a → b → c → d → e → f.
- Verify directory components at all depths.
- Confirm filename endings are checked last.
- In cases where multiple conditions are met, the first true condition in the order takes precedence.
- The default team is `@example/core` if none of the conditions are met.

Current observations and environment feedback always override this skill.
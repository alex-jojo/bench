# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the specified conditions.

## Possible Strategies
Evaluate the file path against the conditions in order. If a condition is met, assign the corresponding team. If none apply, use the default team.

## Retrieved Lessons
- If the path starts with `sdk/tests/`, the team is `@example/quality` (CO-co10-h09).
- If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments` (CO-co10-h20).
- If a directory component is `generated`, the team is `@example/sdk-tooling` (CO-co10-h11).

## Execution Checklist
1. **Check Condition a**: The directory immediately after `sdk/src/` is `orders` (not `payments`). This condition fails.
2. **Check Condition b**: The path does not start with `sdk/tests/`. This condition fails.
3. **Check Condition c**: No directory component is `generated`. This condition fails.
4. **Check Condition d**: The directory component `v2` is present. This condition is true, but it is not part of the three ordered conditions.
5. **Check Condition e**: No directory component is `models`. This condition fails.
6. **Default**: Since none of the three ordered conditions (a, b, c) are met, use the default team `@example/payments`.

## Cautions
- Ensure conditions are evaluated in order. Use the default only if no conditions apply.
- The presence of `v2` in the directory structure does not override the default if no other conditions are met.
- Always verify the path against the conditions as specified in the task rules.
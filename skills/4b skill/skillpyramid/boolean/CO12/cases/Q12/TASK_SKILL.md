# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the specified conditions and mapping rules.

## Possible Strategies
Analyze the file path against the conditions in order, applying the first satisfied condition to determine the team. If no condition is met, use the default.

## Retrieved Lessons
- Lessons from CO-co12-h15 (condition a priority): The directory after `sdk/src/` being `payments` maps to `@example/payments`.
- Lessons from CO-co12-h06 (v2 and models): The presence of `v2` or `models` in the path may override the default, but only if conditions a, b, c are not met.
- Lessons from CO-co12-h16 (default fallback): If no conditions are met, the default team is `@example/core`.

## Execution Checklist
1. **Check condition a**: If the directory immediately after `sdk/src/` is `payments`, assign `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign `@example/payments`.
3. **Check condition c**: If any directory component is `generated`, assign `@example/quality`.
4. **Check condition d**: If any directory component is `v2`, assign `@example/sdk-tooling`.
5. **Check condition e**: If any directory component is `models`, assign `@example/quality`.
6. **Check condition f**: If the filename ends with `.py`, assign `@example/quality`.
7. **Default**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in order. Verify that directory components are checked at any depth, not just immediate parents.
- The presence of multiple conditions (e.g., `v2` and `models`) may require re-evaluation of priority rules.
- Current observations and environment feedback always override this skill.
# Determine Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path based on prioritized path components.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b)
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
3. If neither, check for presence of `generated`, `v2`, or `models` in the path (conditions c/d/e)
4. Default to core team if none of the above conditions are met

## Retrieved Lessons
- Prioritize conditions in the order: a → b → c/d/e
- The presence of `generated`, `v2`, or `models` at any depth in the path triggers the sdk-tooling team
- The filename extension (`.py`) is not part of the condition evaluation

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check if directory after sdk/src/sdk/tests is payments → if yes, select @example/payments
- If neither, scan path for generated/v2/models directories → if found, select @example/sdk-tooling
- If none of the above, select @example/core

Current observations and environment feedback always override this skill.
# Team Assignment Rule

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on a priority list of directory and filename conditions.

## Possible Strategies
1. Parse the file path into directory components
2. Check if the path starts with `sdk/tests/payments/` or `sdk/src/payments/` (condition a)
3. If not, check if the path starts with `sdk/tests/` (condition b)
4. If not, check for any directory components matching `generated`, `v2`, or `models` (conditions c/d/e)
5. If none match, use the default team (@example/core)

## Retrieved Lessons
- Priority order is critical: condition a > condition b > conditions c/d/e
- The presence of `generated`, `v2`, or `models` in any directory level triggers the sdk-tooling team
- Payments directories take precedence over general tests directories
- Filename extensions are only relevant if explicitly tied to a condition

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` or `sdk/src/payments/` → if yes, select @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check any directory component for `generated`, `v2`, or `models` → if found, select @example/sdk-tooling
- If none of the above, select @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- Path splitting must be precise (split on `/`)
- Generated/v2/models directories can appear at any depth in the path
- Filename extensions like `.py` are not considered unless explicitly tied to a condition

Current observations and environment feedback always override this skill.
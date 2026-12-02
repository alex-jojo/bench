# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## Possible Strategies
1. Split the file path into directory components and check conditions in priority order:
   - **Condition a**: Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
   - **Condition b**: Check if path starts with `sdk/tests/` → assign to @example/quality
   - **Condition c**: Check if path contains `generated`, `v2`, or `models` at any depth → assign to @example/sdk-tooling
2. If none of the conditions are met, use the default team @example/core

## Retrieved Lessons
- Use priority conditions (payments directory, tests path, or model/generated/v2 directories) and default fallback for team assignment
- Conditions must be evaluated in strict order (a > b > c)
- Default applies only if all conditions are explicitly false

## Execution Checklist
- Split path into components: ["sdk", "src", "orders", "v1", "custom", "codecs", "dispatch_codec.py"]
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → false
- Check if path starts with `sdk/tests/` → false
- Check if any component is `generated`, `v2`, or `models` → false
- Use default team @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- Default applies only when all conditions are explicitly false
- Filename extensions (e.g., .py) are not part of the conditions

Current observations and environment feedback always override this skill.
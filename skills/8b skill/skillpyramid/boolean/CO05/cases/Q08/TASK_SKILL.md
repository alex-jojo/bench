# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by evaluating structured conditions against the CODEOWNERS policy.

## Possible Strategies
1. Parse the file path into directory components
2. Check condition a: if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
3. Check condition b: if the path starts with `sdk/tests/`
4. Check condition c/d/e: if any directory component is exactly `generated`, `v2`, or `models` (at any depth)
5. Apply default (`@example/core`) if none of the conditions match

## Retrieved Lessons
- Paths with `generated` directories map to `@example/core` (CO-co05-h18)
- Paths starting with `sdk/tests/` map to `@example/quality` (CO-co05-h13)
- Payments directories (condition a) map to `@example/payments` (CO-co05-h04)
- Condition b takes precedence over c/d/e (CO-co05-h17)

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - If yes → `@example/payments`
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → `@example/quality`
- **Check condition c/d/e**: Is any directory component exactly `generated`, `v2`, or `models`?  
  - If yes → `@example/core`
- **Default**: If none of the above → `@example/core`

## Cautions
- Condition order is critical: a > b > c/d/e
- Generated/v2/models directories do not override condition b
- Default applies only when all conditions fail
- File extensions (e.g., `.py`) are not part of the conditions

Current observations and environment feedback always override this skill.
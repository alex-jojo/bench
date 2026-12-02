# Codeowner Determination by Path Structure

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file based on its path, with priority given to the `payments` directory immediately after `sdk/src/` or `sdk/tests/`, or other structured conditions.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory after `sdk/src/` or `sdk/tests/`).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If neither, check if the path contains `generated`, `v2`, or `models` directories (condition c/d/e).
4. If none of the above, check if the filename ends with `.py` (default condition f).

## Retrieved Lessons
- **CO-co11-h06**: Prioritizes `payments` directory over deeper components like `v2` or `models`.
- **CO-co11-h08**: Assigns `@example/payments` for paths starting with `sdk/tests/payments/`.
- **CO-co11-h15**: Ensures `payments` directory is the immediate child of `sdk/src/` or `sdk/tests/`.
- **CO-co11-h11-revised**: Overrides other conditions if `payments` is the immediate child.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - For `sdk/tests/orders/v2/generated/models/test_dispatch.py`, the directory after `sdk/tests/` is `orders`, so **no**.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes, so assign `@example/quality`.
3. **Check condition c/d/e**: If condition b is true, skip deeper checks.  
   - No further action needed.

## Cautions
- Conditions must be evaluated in order: a → b → (c/d/e) → f.
- `payments` directory takes precedence over other conditions.
- Ensure filename ending with `.py` is only checked if all other conditions fail.
- The path `sdk/tests/orders/v2/generated/models/test_dispatch.py` satisfies condition b, so the team is `@example/quality`.

Current observations and environment feedback always override this skill.
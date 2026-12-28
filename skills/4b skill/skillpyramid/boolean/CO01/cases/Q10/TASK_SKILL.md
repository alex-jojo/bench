# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path based on directory structure and condition evaluation.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e, and f in order. Condition b (path starts with `sdk/tests/`) takes precedence over other conditions. If none apply, use the default team.

## Retrieved Lessons
- **CO-co01-h20**: The path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies condition b and maps to `@example/quality`.
- **CO-co01-h09**: Delegates to the file path analysis skill for paths starting with `sdk/tests/`.
- **CO-co01-h19**: Applies the shared path analysis skill to determine team ownership for paths starting with `sdk/tests/`.

## Execution Checklist
1. **Check if the path starts with `sdk/tests/` (condition b)**:
   - The file path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, satisfying condition b.
   - **Team assigned**: `@example/quality` (as per CO-co01-h20).

2. **Verify no other conditions override**:
   - No `generated`, `v2`, or `models` directories are present.
   - Filename does not end with `.py`.

3. **Default team**:
   - If no conditions apply, default to `@example/core`.

## Cautions
- Conditions must be evaluated in order. Generated, v2, and models directories may overlap but are checked after condition b.
- Filename ending with `.py` is only relevant if no other conditions apply.
- Current observations and environment feedback always override this skill.
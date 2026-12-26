# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the repository team ownership for a file path based on a strict hierarchical evaluation of conditions (a > b > c/d/e) and a default fallback.

## Possible Strategies
Evaluate the file path against conditions in strict order:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If false, check if the path starts with `sdk/tests/` (condition b)
3. If false, check for any directory component containing `generated`, `v2`, or `models` at any depth (conditions c/d/e)
4. If none apply, use the default `@example/core`

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Provides structure for hierarchical condition evaluation
- **path-based-team-assignment-logic**: Defines evaluation order and team mapping
- **CO-co01-h14**: Confirms paths starting with `sdk/src/payments/` map to `@example/payments`
- **CO-co01-h02**: Notes that presence of `generated`, `v2`, or `models` may influence team assignment if condition a is true and filename ends with `.py`

## Execution Checklist
1. **Parse the file path**: `sdk/src/payments/v2/generated/models/refund.py`
2. **Check condition a**: The directory immediately after `sdk/src/` is `payments` → **True**
3. **Apply condition a mapping**: Assign `@example/payments` as condition a is satisfied
4. **Skip further checks**: Since condition a is the first true condition, no other conditions are evaluated
5. **Final team assignment**: `@example/payments`

## Cautions
- Strictly follow evaluation order (a > b > c/d/e)
- Default team assignment (`@example/core`) is only used when all conditions fail
- File extensions (`.py`) are only relevant for condition f, which is not used here
- Presence of `generated`, `v2`, or `models` directories does not override condition a if it is true

Current observations and environment feedback always override this skill.
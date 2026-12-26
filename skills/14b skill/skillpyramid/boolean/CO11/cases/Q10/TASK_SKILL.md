# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate path components in strict hierarchical order: 
1. Check for `payments` directory immediately after `sdk/src/` or `sdk/tests/`
2. Check if path starts with `sdk/tests/`
3. Check for any directory component containing `generated`, `v2`, or `models`
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Evaluates path components in prioritized order (a > b > c/d/e > f)
- **CO-co11-h05**: Confirms `@example/quality` for paths starting with `sdk/tests/`
- **CO-co11-h07**: Shows `@example/core` can override `payments` when `v2`/`models` are present
- **CO-co11-h09**: Suggests `@example/sdk-tooling` for `sdk/tests/` paths with `generated`/`v2`/`models` and `.py` files

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If true → `@example/payments`
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If true → `@example/quality`
3. **Check condition c/d/e**: Does any directory component contain `generated`, `v2`, or `models`?
   - If true → `@example/sdk-tooling`
4. **Check condition f**: Does the filename end with `.py`?
   - If true → `@example/core`
5. **Default**: If none match → `@example/core`

## Cautions
- Evaluation order is strictly hierarchical (a > b > c/d/e > f)
- `@example/quality` takes precedence over `@example/sdk-tooling` even if `v2`/`models` are present
- `@example/core` is the fallback for files not matching any specific condition
- Filename business purpose is ignored per rules

Current observations and environment feedback always override this skill.
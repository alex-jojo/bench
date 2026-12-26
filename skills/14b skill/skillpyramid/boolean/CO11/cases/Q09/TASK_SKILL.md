# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate path components in strict order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Evaluates path components in prioritized order for team assignment
- **CO-co11-h05**: Confirms `@example/quality` for paths starting with `sdk/tests/`
- **CO-co11-h07**: Shows `@example/core` can override condition a when `b` and `(d OR e)` are true
- **CO-co11-h17**: Demonstrates `.py` files with `v2/models` map to `@example/core`, but `.ts` files follow different logic
- **CO-co11-h09**: Confirms `@example/sdk-tooling` for paths with `b` + `c/d/e` + `.py`

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/custom/models/dispatch.ts` → [sdk, src, orders, v1, custom, models, dispatch.ts]
2. Check condition a: Is the directory immediately after `sdk/src/` exactly `payments`? → No (it's `orders`)
3. Check condition b: Does the path start with `sdk/tests/`? → No (it starts with `sdk/src/`)
4. Check conditions c/d/e: Does any directory component contain `generated`, `v2`, or `models`? → Yes (`models` is present)
5. Apply first matching condition: Since condition e is true, assign `@example/sdk-tooling`
6. Final check: Does the filename end with `.py` (condition f)? → No (it's `.ts`), so no override

## Cautions
- Strictly follow evaluation order: a > b > (c/d/e) > f
- `.py` files may trigger different rules (see CO-co11-h17 and CO-co11-h09)
- Default to `@example/core` only when no conditions a, b, or (c/d/e) are met
- Avoid assuming `.ts` files follow the same logic as `.py` files

Current observations and environment feedback always override this skill.
# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path components in strict order of precedence:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If neither, check if any directory component is `generated`, `v2`, or `models` AND file ends with `.py` (conditions c/d/e + f)
4. Default to `@example/core` if all conditions fail

## Retrieved Lessons
- **path-to-team-mapping-with-condition-precedence**: Ordered evaluation of path conditions with explicit precedence rules
- **hierarchical-path-to-team-mapping-with-condition-precedence**: Payments module > tests path > generated/v2/models + .py precedence hierarchy
- **CO-co09-h12**: Dispatch codec files in generated directories map to quality team when under `sdk/tests/`

## Execution Checklist
1. **Check condition a**: Split path on `/`, verify if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (ignoring filename and later `payments` directories)
   - If true → assign `@example/payments`
2. **Check condition b**: If path starts with `sdk/tests/` and condition a is false
   - If true → assign `@example/quality`
3. **Check condition c/d/e + f**: If neither a nor b is true, check if any directory component is `generated`, `v2`, or `models` (at any depth) AND filename ends with `.py`
   - If true → assign `@example/sdk-tooling`
4. **Default**: If all conditions fail → assign `@example/core`

## Cautions
- Ensure strict evaluation order: a > b > (c/d/e + f) > default
- Verify directory depth: `generated`, `v2`, and `models` can appear at any depth in the path
- Confirm filename extension: only `.py` files qualify for condition 3
- Do not assume `@example/sdk-tooling` for paths starting with `sdk/tests/` (condition b takes precedence)

Current observations and environment feedback always override this skill.
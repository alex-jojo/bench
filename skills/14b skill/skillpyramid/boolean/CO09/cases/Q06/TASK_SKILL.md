# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path conditions in strict order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If false, check if path starts with `sdk/tests/` (condition b)
3. If false, check if any directory component is `generated`, `v2`, or `models` AND file ends with `.py` (conditions c/d/e + f)
4. Default to `@example/core` if all conditions fail

## Retrieved Lessons
- **path-to-team-mapping-with-condition-precedence**: Ordered evaluation of path conditions with explicit precedence rules
- **hierarchical-path-to-team-mapping-with-condition-precedence**: Payments module > tests path > generated/v2/models + .py precedence pattern
- **CO-co09-h12**: Paths starting with `sdk/tests/` containing `v2` or `models` map to `@example/quality`
- **CO-co09-h03**: Paths starting with `sdk/tests/` map to `@example/quality` regardless of other conditions
- **CO-co09-h19**: Condition a (payments module) takes precedence over all other conditions
- **CO-co09-h05**: `v2` directories map to `@example/sdk-tooling` only when higher conditions (a and b) are false

## Execution Checklist
1. **Check condition a**: Split path on `/` and verify if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` 
   - If true → assign `@example/payments`
2. **Check condition b**: Verify if path starts with `sdk/tests/`
   - If true → assign `@example/quality`
3. **Check conditions c/d/e + f**: 
   - Scan all directory components for `generated`, `v2`, or `models` at any depth
   - Confirm filename ends with `.py`
   - If both true → assign `@example/sdk-tooling`
4. **Default assignment**: If none of the above conditions match → assign `@example/core`

## Cautions
- Must strictly follow condition evaluation order (a → b → c/d/e + f → default)
- Generated/v2/models check applies to any depth, not just immediate parent
- .py file extension is required for generated/v2/models condition
- Paths starting with `sdk/tests/` always map to `@example/quality` unless overridden by condition a
- Do not assume `v2` or `models` override condition b unless all higher conditions are false

Current observations and environment feedback always override this skill.
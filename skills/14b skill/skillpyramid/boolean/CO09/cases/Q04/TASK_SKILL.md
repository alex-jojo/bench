# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path conditions in strict order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. If not, check if path starts with `sdk/tests/`
3. If not, check if any directory component is `generated`, `v2`, or `models` AND filename ends with `.py`
4. Default to `@example/core` if none apply

## Retrieved Lessons
- From `path-to-team-mapping-with-condition-precedence`: Payments module condition (a) takes precedence over all other conditions. Test paths (b) only apply when payments condition is false. Generated/v2/models directories with .py files map to sdk-tooling when no higher conditions apply.
- From `CO-co09-h05`: Paths containing `v2` at any depth are assigned to `@example/sdk-tooling` unless overridden by a higher condition. `@example/payments` is only assigned when the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`.
- From `CO-co09-h03`: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a.

## Execution Checklist
1. Split the path on `/` and identify the directory immediately after `sdk/src/` or `sdk/tests/`
   - If it is exactly `payments`, assign `@example/payments`
2. If step 1 is false, check if the path starts with `sdk/tests/`
   - If true, assign `@example/quality`
3. If steps 1-2 are false, check if any directory component is `generated`, `v2`, or `models` AND the filename ends with `.py`
   - If true, assign `@example/sdk-tooling`
4. If none of the above conditions are met, assign `@example/core`

## Cautions
- Ensure condition a (payments module) is evaluated first and takes precedence over all other conditions
- Handle `.ts` files correctly (not `.py`) in condition 3
- Verify generated directories at any depth in condition 3
- Default to `@example/core` only when no other conditions apply

Current observations and environment feedback always override this skill.
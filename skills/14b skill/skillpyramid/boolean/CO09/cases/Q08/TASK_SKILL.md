# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path conditions in strict order:
1. Check if the file belongs to the payments module (`sdk/src/payments/` or `sdk/tests/payments/`)
2. If not, check if the path starts with `sdk/tests/`
3. If not, check if any directory component is `generated`, `v2`, or `models` AND the file ends with `.py`
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- From `path-to-team-mapping-with-condition-precedence`: Condition a (payments module) takes precedence over all other conditions. Condition b (tests path) applies only when a is false. Generated/v2/models + .py condition applies only when a and b are false.
- From `CO-co09-h12`: Paths starting with `sdk/tests/` and containing `v2` or `models` should be assigned to `@example/quality`.
- From `CO-co09-h05`: Paths containing `v2` are assigned to `@example/sdk-tooling`, but only when not under `sdk/tests/` or `payments` module.

## Execution Checklist
1. **Check for payments module**:
   - Split the path on `/`
   - Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
   - If true → assign `@example/payments`

2. **Check for tests path**:
   - If the path starts with `sdk/tests/` (condition b)
   - If true → assign `@example/quality` (even if `v2` or `models` are present)

3. **Check for generated/v2/models + .py**:
   - If any directory component is `generated`, `v2`, or `models` AND the filename ends with `.py`
   - If true → assign `@example/sdk-tooling`

4. **Default assignment**:
   - If none of the above conditions are met → assign `@example/core`

## Cautions
- Always evaluate conditions in strict order: a → b → c/d/e + f → default
- The presence of `v2` or `models` does not override condition b if the path starts with `sdk/tests/`
- The `generated` directory must be present at any depth, not just the immediate parent
- File extension check is only relevant when combined with `generated`, `v2`, or `models`

Current observations and environment feedback always override this skill.
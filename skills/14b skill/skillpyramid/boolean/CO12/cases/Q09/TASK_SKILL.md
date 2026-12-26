# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a CODEOWNERS team label to a file path based on the presence of specific directory components and naming conventions.

## Possible Strategies
Evaluate the file path against three ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if any directory component is `generated`, `v2`, or `models` at any depth (conditions c, d, e).
3. Check if the filename ends with `.py` (condition f).

If none of these conditions are met, default to `@example/core`.

## Retrieved Lessons
- **generated-model-directory-core-assignment**: Files with `generated`, `v2`, or `models` directories at any depth are assigned to `@example/core`.
- **CO-co12-h07**: Paths starting with `sdk/tests/payments/` are assigned to `@example/payments` unless overridden by deeper directories like `generated` or `v2`.
- **CO-co12-h17**: If a path starts with `sdk/tests/` and contains `models`, assign to `@example/quality`.

## Execution Checklist
1. **Check for `payments` directory**: 
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for `generated`, `v2`, or `models` directories**:
   - If any of these directories appear at any depth, assign to `@example/core`.
3. **Check for `.py` extension**:
   - If the filename ends with `.py`, assign to `@example/core` (if not already assigned).
4. **Default assignment**:
   - If none of the above conditions are met, assign to `@example/core`.

## Cautions
- The presence of `generated`, `v2`, or `models` directories takes precedence over other conditions.
- Paths starting with `sdk/tests/payments/` may be assigned to `@example/payments` unless overridden by deeper directories.
- The `.py` extension alone does not determine ownership unless other conditions are not met.

Current observations and environment feedback always override this skill.
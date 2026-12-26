# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path based on CODEOWNERS policy rules, prioritizing directory patterns and file extensions.

## Possible Strategies
Evaluate file paths against ordered conditions: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c, d, e).
3. Check if the file ends with `.py` and is in a test directory (condition f).

## Retrieved Lessons
- **generated-model-directory-core-assignment**: Assign paths with `generated`, `v2`, or `models` directories to `@example/core`, overriding other conditions.
- **CO-co12-h12**: If the path starts with `sdk/tests/`, assign to `@example/quality` unless overridden by `generated`, `v2`, or `models`.
- **CO-co12-h17**: If the path starts with `sdk/tests/` and contains `models`, assign to `@example/quality`.

## Execution Checklist
1. **Check for `payments` directory**: 
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check for `generated`, `v2`, or `models` directories**:
   - If any of these directories are present at any depth, assign to `@example/core`.
3. **Check for test files ending in `.py`**:
   - If the path starts with `sdk/tests/` and the file ends with `.py`, assign to `@example/quality` unless overridden by step 2.
4. **Default assignment**:
   - If none of the above conditions apply, assign to `@example/core`.

## Cautions
- The order of condition evaluation is critical. Presence of `generated`, `v2`, or `models` overrides other conditions.
- Paths starting with `sdk/tests/` may be assigned to `@example/quality` unless overridden by `generated`, `v2`, or `models`.
- Ensure that the evaluation follows the strict order: `payments` check → `generated`, `v2`, `models` check → test file check.

Current observations and environment feedback always override this skill.
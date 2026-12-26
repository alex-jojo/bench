# Path-to-Team Mapping for CODEOWNERS Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on CODEOWNERS rules, prioritizing the payments module override.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) and assign to `@example/payments` if true.
2. If not, check if the path starts with `sdk/tests/` (condition b) and assign to `@example/quality` if true.
3. If neither, check for presence of `generated`, `v2`, or `models` directories (conditions c/d/e) and assign to `@example/sdk-tooling` if true.
4. Default to `@example/core` if none match.

## Retrieved Lessons
- **sdk-path-to-payments-team**: Directly maps paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to `@example/payments`, overriding other conditions.
- **CO-co07-h06**: Assigns `@example/quality` to test paths not in the payments module.
- **CO-co07-h08**: Assigns `@example/payments` to test paths containing `generated`, `v2`, or `models` directories, but only after confirming the payments module rule does not apply.

## Execution Checklist
1. **Check for payments module override**:
   - Confirm the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
   - If true, assign `@example/payments` unconditionally.
2. **Check for test paths**:
   - If the path starts with `sdk/tests/` but not in the payments module, assign `@example/quality`.
3. **Check for generated/v2/models directories**:
   - If the path contains `generated`, `v2`, or `models` at any depth and is not in the payments module, assign `@example/sdk-tooling`.
4. **Default assignment**:
   - If none of the above apply, assign `@example/core`.

## Cautions
- Always prioritize condition a (payments module) over other conditions.
- Ensure that paths containing `generated`, `v2`, or `models` are only assigned to `@example/sdk-tooling` if the payments module rule does not apply.
- The default team `@example/core` should only be used when no other conditions are met.

Current observations and environment feedback always override this skill.
# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path in a code repository using predefined conditions and fallback logic.

## Possible Strategies
Evaluate file path components against ordered conditions using directory structure, file type, and generated markers to select the appropriate team label. Prioritize conditions in the following order: (a AND (c/d/e)) → @example/core, then a → @example/payments, then b → @example/sdk-tooling, with @example/core as the default.

## Retrieved Lessons
- **CO-co12-h05**: When a file path starts with `sdk/tests/payments/` (condition a) and contains `generated`, `v2`, or `models` (conditions c/d/e), the team is `@example/core` instead of `@example/payments`.
- **CO-co12-h08**: Files under `sdk/tests/` with `generated`, `v2`, or `models` directories are owned by `@example/core`.
- **CO-co12-h17**: The presence of `models` in the path overrides the `payments` directory rule for team assignment.

## Execution Checklist
1. **Check Condition 1**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) **AND** contains `generated`, `v2`, or `models` (conditions c/d/e) at any depth, assign `@example/core`.
2. **Check Condition 2**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) **AND** does **not** contain `generated`, `v2`, or `models`, assign `@example/payments`.
3. **Check Condition 3**: If the path starts with `sdk/tests/` (condition b) **AND** does **not** satisfy condition 1, assign `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order. Condition 1 takes precedence over condition 2 and 3.
- Avoid assuming command availability from other tasks. This skill is based on path analysis, not executable actions.
- Files ending with `.ts` (e.g., TypeScript) are not evaluated under condition f (`.py` files), so they do not trigger `@example/sdk-tooling` unless other conditions apply.

Current observations and environment feedback always override this skill.
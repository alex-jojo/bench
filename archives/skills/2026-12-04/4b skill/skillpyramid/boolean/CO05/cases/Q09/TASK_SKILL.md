# Determine Team from File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path based on directory structure rules, prioritizing conditions in the order: payments directory after sdk/src or sdk/tests, path starting with sdk/tests, directory components matching generated/v2/models, and default to core.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign to `@example/payments`.
2. If condition a fails, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b fail, check for `generated`, `v2`, or `models` in any directory component (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
4. If none of the above, assign to `@example/core`.

## Retrieved Lessons
- **payments-team-determination**: Prioritizes `payments` directory analysis after `sdk/src/` or `sdk/tests/`.
- **CO-co05-h04**: Ensures condition evaluation order (a → b → c/d/e → default).
- **sdk-team-assignment-pattern**: Validates directory component checks and default fallback.

## Execution Checklist
- Split the path into components starting from `sdk/`.
- Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → assign `@example/payments`.
- If not, check if the path starts with `sdk/tests/` → assign `@example/quality`.
- If not, check for `generated`, `v2`, or `models` in any directory → assign `@example/sdk-tooling`.
- If none match, assign `@example/core`.

## Cautions
- Always evaluate conditions in order: `payments` → `tests` → `generated/v2/models` → default.
- Verify path splitting accuracy to ensure correct directory analysis.
- Current observations and environment feedback always override this skill.
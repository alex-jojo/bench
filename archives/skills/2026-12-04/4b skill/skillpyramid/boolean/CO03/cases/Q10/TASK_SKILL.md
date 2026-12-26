# Code Owners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check if any directory component is exactly `v2` (condition d).
3. Check if any directory component is exactly `models` (condition e).
4. Use the default team if none of the conditions are met.

## Retrieved Lessons
- If the path contains `v2` (e.g., `sdk/tests/orders/v2/...`), the team is `@example/quality`.
- If the path contains `generated` (e.g., `sdk/tests/payments/v2/generated/...`), the team is `@example/sdk-tooling`.
- If the path starts with `sdk/tests/` (e.g., `sdk/tests/orders/...`), the team is `@example/quality`.
- If the path contains `models` (e.g., `sdk/tests/orders/v2/custom/models/...`), the team is `@example/core`.

## Execution Checklist
- Check if the path starts with `sdk/tests/`:
  - If true, use `@example/quality`.
- Check if any directory component is `v2`:
  - If true, use `@example/quality`.
- Check if any directory component is `models`:
  - If true, use `@example/core`.
- If none of the above, use the default team `@example/core`.

## Cautions
- Conditions are evaluated in order of priority: `sdk/tests/`, `v2`, `models`.
- Ensure the path is correctly parsed and all directory components are checked.
- Current observations and environment feedback always override this skill.
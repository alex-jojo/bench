# SDK Team Assignment Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on its directory structure and the prioritized conditions defined in the task.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
2. If condition b is not met, check for directories `generated`, `v2`, or `models` at any depth (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
3. If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **sdk-team-assignment-pattern**: Maps paths to teams based on directory structure and prioritized conditions.
- **payments-team-determination**: Specifically handles paths with `payments` directory after `sdk/src/` or `sdk/tests/`.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign to `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`? If yes, assign to `@example/quality`.
- **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` in any directory? If yes, assign to `@example/sdk-tooling`.
- **Default**: If none of the above, assign to `@example/core`.

## Cautions
- Conditions are evaluated in order: a → b → c/d/e → default.
- Ensure the path is correctly parsed and conditions are checked in sequence.
- The presence of multiple conditions (e.g., `generated` and `v2`) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

Current observations and environment feedback always override this skill.
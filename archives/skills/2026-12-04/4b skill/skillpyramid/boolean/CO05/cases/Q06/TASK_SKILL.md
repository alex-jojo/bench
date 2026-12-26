# SDK Team Assignment Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file in the sdk directory based on its path structure and directory components.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions 1 and 2 are false, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **payments-team-determination**: Prioritizes checking for `payments` directory immediately after `sdk/src/` or `sdk/tests/`.
- **CO-co05-h04**: Ensures conditions are evaluated in order: `payments` → `tests` → `generated/v2/models` → default.
- **sdk-team-assignment-pattern**: Maps directory components to team assignments based on the prioritized conditions.

## Execution Checklist
- **Check path structure**: 
  - Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? 
  - If yes, assign to `@example/payments`.
- **Else**, does the path start with `sdk/tests/`? 
  - If yes, assign to `@example/quality`.
- **Else**, does the path contain any of the following directory components at any depth: `generated`, `v2`, or `models`? 
  - If yes, assign to `@example/sdk-tooling`.
- **Else**, assign to `@example/core`.

## Cautions
- Ensure directory checks are performed in order of priority (a → b → c/d/e).
- Avoid assuming file content when path analysis is ambiguous.
- The presence of multiple conditions (e.g., `generated` and `v2`) does not override the first applicable condition.
- Current observations and environment feedback always override this skill.
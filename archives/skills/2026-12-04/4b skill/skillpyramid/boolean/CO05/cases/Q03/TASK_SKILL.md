# Payments Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path based on its directory structure using prioritized conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a fails, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b fail, check for `generated`, `v2`, or `models` in any directory component (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
4. If none of the above, assign to `@example/core`.

## Retrieved Lessons
- **payments-team-determination**: Prioritizes checking the "payments" directory immediately after `sdk/src/` or `sdk/tests/`.
- **CO-co05-h06**: Delegates team assignment for `sdk/tests/payments/` paths to the payments-team-determination skill.
- **sdk-team-assignment-pattern**: Ensures conditions are evaluated in order: payments → tests → generated/v2/models → default.

## Execution Checklist
- **Check path structure**: 
  - Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? 
    - Yes → Assign to `@example/payments`.
    - No → Proceed to next condition.
- **Check if path starts with `sdk/tests/`**:
  - Yes → Assign to `@example/quality`.
  - No → Proceed to next condition.
- **Check for `generated`, `v2`, or `models` in any directory**:
  - Yes → Assign to `@example/sdk-tooling`.
  - No → Assign to `@example/core`.

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → default.
- Avoid conflating directory depth with immediate parent checks (e.g., `generated/models/` does not override `payments/` if present).
- The filename extension (e.g., `.ts`) does not affect team assignment unless explicitly defined in conditions.

Current observations and environment feedback always override this skill.
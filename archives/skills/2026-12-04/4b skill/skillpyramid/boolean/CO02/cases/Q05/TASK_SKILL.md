# Determine Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy rules.

## Possible Strategies
Evaluate the file path against the repository's CODEOWNERS policy conditions in order. The first matching condition determines the team. If no condition is met, use the default.

## Retrieved Lessons
- **payments-core-logic**: Handles directory-based team determination with precedence for `payments` directory checks.
- **CO-co02-h06**: Delegates test files under `sdk/tests/` to shared payments logic.
- **CO-co02-h08**: Uses shared payments logic for test directories with versioning and generated/models components.

## Execution Checklist
1. Split the path into components: `sdk/tests/payments/v2/generated/models/refund.test.ts`.
2. Check if the directory immediately after `sdk/tests/` is `payments` (condition a). 
   - Yes, the directory is `payments` → Team is `@example/payments`.
3. No further conditions are checked since condition a is met.

## Cautions
- Ensure the path is parsed correctly and conditions are checked in order.
- The default label must be used if no conditions are met.
- The `payments` directory check (condition a) takes precedence over other conditions.
- The file extension `.ts` is irrelevant for team determination in this case.
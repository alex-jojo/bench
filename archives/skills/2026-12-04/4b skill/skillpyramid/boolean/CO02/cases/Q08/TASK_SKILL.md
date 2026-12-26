# determine-codeowner-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and file naming conventions, following the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against a series of prioritized conditions related to directory structure and filename patterns. The first matching condition determines the team, with a default fallback if no conditions are met.

## Retrieved Lessons
- Lessons from CO-co02-h06, CO-co02-h08, and CO-co02-h20 about test file path analysis and shared payments logic.
- Lessons from CO-co02-h10 about delegating to shared payments-core-logic for test paths.

## Execution Checklist
1. Split the path into components and check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b). If true, proceed to evaluate other conditions.
3. Check if any of the following are true:
   - A directory component is exactly `generated` (condition c).
   - A directory component is exactly `v2` (condition d).
   - A directory component is exactly `models` (condition e).
   If any of these are true, assign the corresponding team based on the first matching condition.
4. If none of the conditions are met, use the default team (`@example/core`).

## Cautions
- Ensure conditions are evaluated in strict order. Avoid assuming command availability beyond the provided action space.
- For test files under `sdk/tests/payments/`, condition a takes precedence over other conditions.
- The filename extension (e.g., `.ts`) is not directly used in team determination but may influence context in some cases.
- Current observations and environment feedback always override this skill.
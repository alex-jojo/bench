# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct CODEOWNERS team for a file path based on directory structure and filename patterns.

## Possible Strategies
1. Split the file path into components.
2. Check conditions a, b, c, d, e in order.
3. Apply the first matching condition to determine the team.
4. Use the default if no conditions are met.

## Retrieved Lessons
- If a file path contains a directory named `generated`, the team is `@example/sdk-tooling` (CO-co02-h04, CO-co02-h16).
- If a file path starts with `sdk/tests/`, the team is `@example/quality` (CO-co02-h06).
- If a file path contains a directory named `models`, the team is `@example/core` (CO-co02-h19).
- If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments` (CO-co02-h09).

## Execution Checklist
1. Split the path into components.
2. Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, team is `@example/payments`.
3. Check if the path starts with `sdk/tests/` (condition b). If true, team is `@example/quality`.
4. Check if any directory component is `generated` (condition c). If true, team is `@example/sdk-tooling`.
5. Check if any directory component is `v2` (condition d). If true, team is `@example/core`.
6. Check if any directory component is `models` (condition e). If true, team is `@example/core`.
7. If none of the above, use the default team `@example/core`.

## Cautions
- Conditions are evaluated in strict order. Once a condition is met, subsequent conditions are not checked.
- Filename endings only matter if no directory rules apply.
- The presence of multiple conditions (e.g., `generated` and `models`) does not override the first true condition.
- Always prioritize the first matching condition in the order a → b → c → d → e.
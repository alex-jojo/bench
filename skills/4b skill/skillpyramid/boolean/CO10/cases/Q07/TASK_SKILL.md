# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the specified conditions in order. If none apply, use the default team. Check for the presence of specific directory components and filename patterns to determine the correct team.

## Retrieved Lessons
- **CO-co10-h05**: If the path starts with `sdk/tests/`, the team is `@example/quality`.
- **CO-co10-h12**: If the path starts with `sdk/src/payments/`, the team is `@example/payments`.
- **CO-co10-h18**: If the path contains the directory `generated`, the team is `@example/core`.
- **CO-co10-h06**: If the path contains the directory `v2`, the team is `@example/sdk-tooling`.

## Execution Checklist
1. Split the path into components and check for the presence of specific directories and filename patterns.
2. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, assign `@example/payments`.
4. Check if any directory component is `generated` (condition c). If true, assign `@example/core`.
5. Check if any directory component is `v2` (condition d). If true, assign `@example/sdk-tooling`.
6. If none of the above conditions are met, use the default team `@example/payments`.

## Cautions
- Conditions are checked in order of priority: a, b, c, d.
- The default team is used only when none of the conditions are met.
- Ensure the path is parsed correctly and all directory components are checked for the specified conditions.
- The filename ending in `.py` (condition f) is not used for team assignment in this context.
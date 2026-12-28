# determine-file-owner-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on directory structure and filename rules with prioritized condition checks.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` is exactly `payments` (condition a). If true, assign to `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If not, check for a directory component exactly `generated` (condition c). If true, assign to `@example/sdk-tooling`.
4. If not, check for a directory component exactly `v2` (condition d). If true, assign to `@example/core`.
5. If not, check for a directory component exactly `models` (condition e). If true, assign to `@example/core`.
6. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **path-based-team-assignment**: Uses prioritized conditions to map directories to teams.
- **CO-co05-h02**: Applies condition checks in strict priority order to SDK source files.
- **CO-co05-h01**: Delegates to a shared path analysis skill for consistent team assignment.

## Execution Checklist
- Split the file path into components.
- Check if the directory after `sdk/src/` is `payments` (condition a).
- If not, check if the path starts with `sdk/tests/` (condition b).
- If not, check if any directory component is `generated` (condition c).
- If not, check if any directory component is `v2` (condition d).
- If not, check if any directory component is `models` (condition e).
- If none match, default to `@example/core`.

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c > d > e > default).
- "generated" and "models" directories do not override condition a.
- Filename extensions (e.g., `.py`) only affect condition f (not team assignment).
- The default applies only when none of the conditions are met.
- Always prioritize the first matching condition in the sequence.
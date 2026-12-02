# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/core`.
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
3. If not, check if any directory component is `generated` (condition c). If true, assign `@example/quality`.
4. If not, check if any directory component is `v2` (condition d). If true, assign `@example/core`.
5. If not, check if any directory component is `models` (condition e). If true, assign `@example/sdk-tooling`.
6. If not, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co09-h17**: Delegates path analysis to a shared skill for consistent team assignment.
- **CO-co09-h07**: Applies prioritized directory and filename rules for team assignment.
- **path-based-team-assignment**: Uses strict priority order (b > a > c > d > e > f) and overrides for `generated` directories.

## Execution Checklist
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - For `sdk/src/...`, condition b is false.
- **Check condition a**: Is the directory after `sdk/src/` exactly `payments`?  
  - The directory is `orders`, so condition a is false.
- **Check condition c**: Does any directory component equal `generated`?  
  - Directories are `orders`, `v2`, `custom`, `codecs` → no match.
- **Check condition d**: Does any directory component equal `v2`?  
  - Yes, `v2` is a directory component. Assign `@example/core`.
- **Default**: If none of the conditions are met, use `@example/core`.

## Cautions
- Conditions are evaluated in strict priority order: `sdk/tests/` > `payments` > `generated` > `v2` > `models` > `.py`.
- `generated` directories override all except `sdk/tests/`.
- The default (`@example/core`) is only used when none of the conditions apply.
- Always prioritize the first true condition in the ordered list.
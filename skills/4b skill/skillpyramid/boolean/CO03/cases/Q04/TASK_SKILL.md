# Codeowner Determination by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file based on its path using the repository's CODEOWNERS policy. The path is analyzed to identify the first matching condition (a, b, c, d, e, or f), with the first true condition determining the team. If none apply, the default team is used.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check if any directory component is `v2` (condition d).
4. Check if any directory component is `models` (condition e).
5. Check if any directory component is `generated` (condition c).
6. Check if the filename ends with `.py` (condition f).
7. If none of the above conditions are met, use the default team (`@example/core`).

## Retrieved Lessons
- **CO-co03-h07**: If the path contains `v2`, the team is `@example/quality`.
- **CO-co03-h02**: The presence of `v2` in the path overrides `payments` (condition a) in some cases.
- **CO-co03-h15**: If the path starts with `sdk/tests/`, the team is `@example/quality`.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - If yes, assign `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes, assign `@example/quality`.
- **Check condition d**: Is there a directory component exactly `v2` at any depth?  
  - If yes, assign `@example/quality`.
- **Check condition e**: Is there a directory component exactly `models` at any depth?  
  - If yes, assign `@example/sdk-tooling`.
- **Check condition c**: Is there a directory component exactly `generated` at any depth?  
  - If yes, assign `@example/sdk-tooling`.
- **Check condition f**: Does the filename end with `.py`?  
  - If yes, assign `@example/core`.
- **Default**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in the specified order (a → b → d → e → c → f).
- Verify that directory components are checked at any depth, not just the immediate parent.
- The presence of multiple conditions (e.g., `v2` and `models`) may require prioritizing based on the order of conditions.
- The default team (`@example/core`) applies only when none of the specific conditions are met.
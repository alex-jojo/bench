# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file based on its path using the specified conditions and default rules.

## Possible Strategies
1. Check if the path meets condition a (payments directory after sdk/src/).
2. If not, check condition b (path starts with sdk/tests/).
3. If not, check condition c (directory component is generated).
4. If not, check condition d (directory component is v2).
5. If not, check condition e (directory component is models).
6. If none apply, use the default team.

## Retrieved Lessons
- If the path contains a directory named `v2`, the team is `@example/quality` (CO-co03-h07, CO-co03-h02).
- If the directory after `sdk/src/` is `payments`, the team is `@example/payments` (CO-co03-h04).
- If the path starts with `sdk/tests/`, the team is `@example/quality` (CO-co03-h15).
- If the path contains a directory named `generated`, the team is `@example/payments` (CO-co03-h16).
- If the filename ends with `.py`, it does not override team determination (CO-co03-h06).

## Execution Checklist
- Split the path into components.
- Check if the directory immediately after `sdk/src/` is `payments` (condition a).
- If not, check if the path starts with `sdk/tests/` (condition b).
- If not, check if any directory component is `generated` (condition c).
- If not, check if any directory component is `v2` (condition d).
- If not, check if any directory component is `models` (condition e).
- If none of the conditions are met, assign the default team (`@example/core`).

## Cautions
- Conditions are evaluated in order. Use the first matching condition.
- The presence of multiple conditions (e.g., `v2` and `models`) requires prioritization based on condition order.
- The default team is only used when none of the specific conditions are met.
- The filename ending in `.py` (condition f) does not override team determination.
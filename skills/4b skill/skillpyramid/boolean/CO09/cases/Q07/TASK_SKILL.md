# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path meets condition a (payments directory after sdk/src/ or sdk/tests/).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check if any directory component is `generated` (condition c), `v2` (d), or `models` (e).
4. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co09-h18**: Paths in `sdk/tests/payments/` are assigned to `@example/payments`.
- **CO-co09-h07**: Prioritizes `sdk/tests/` paths over `sdk/src/` paths.
- **path-based-team-assignment**: Conditions are evaluated in strict priority order (a > b > c > d > e > f).

## Execution Checklist
- **Check condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.
  - For `sdk/tests/payments/...`, this is true → assign `@example/payments`.
- **If condition a fails**: Check if the path starts with `sdk/tests/` (condition b).
  - For `sdk/tests/payments/...`, this is true → assign `@example/payments`.
- **If conditions a and b fail**: Check for `generated` (c), `v2` (d), or `models` (e) directories.
  - For `sdk/tests/payments/...`, none apply → default to `@example/core`.
- **If all conditions fail**: Default to `@example/core`.

## Cautions
- Conditions must be checked in strict priority order: `a` > `b` > `c` > `d` > `e` > `f`.
- `generated` directories override all except `sdk/tests/` paths.
- Filename extensions (e.g., `.ts`, `.py`) do not affect team assignment.
- Always verify the path structure against the prioritized conditions before applying defaults.
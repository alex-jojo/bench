# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
Evaluate the file path against prioritized conditions (b > a > c > d > e > f) in order. Use the first true condition to determine the team; otherwise, use the default.

## Retrieved Lessons
- CO-co09-h18: Assigns files in the sdk/tests/payments/ directory to @example/payments.
- CO-co09-h17: Delegates to shared path analysis for consistent team assignment.
- path-based-team-assignment: Prioritizes conditions (b > a > c > d > e > f) and overrides with generated directories.

## Execution Checklist
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/core`.
2. If condition b is false, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign to `@example/payments`.
3. If conditions a and b are false, check if any directory component is `generated` (condition c). If true, assign to `@example/quality`.
4. If conditions a, b, and c are false, check if any directory component is `v2` (condition d). If true, assign to `@example/core`.
5. If conditions a, b, c, and d are false, check if any directory component is `models` (condition e). If true, assign to `@example/sdk-tooling`.
6. If conditions a, b, c, d, and e are false, check if the filename ends with `.py` (condition f). If true, assign to `@example/core`.
7. If none of the conditions are met, default to `@example/core`.

## Cautions
- Conditions are evaluated in strict priority order: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py`.
- `generated` directories override all except `sdk/tests/`.
- Default is only used when none of the conditions are met.
- Current observations and environment feedback always override this skill.
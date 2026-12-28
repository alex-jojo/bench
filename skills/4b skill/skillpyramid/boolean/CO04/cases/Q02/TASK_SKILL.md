# Code Owners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using specific conditions and defaults.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e, and f in order. The first true condition determines the team; otherwise, use the default.

## Retrieved Lessons
- CO-co04-h20: The path starting with `sdk/src/payments/` maps to `@example/payments`.
- CO-co04-h18: The presence of `v2` in the path maps to `@example/core`.
- CO-co04-h06: The presence of `generated` in the path maps to `@example/sdk-tooling`.

## Execution Checklist
1. Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, assign to `@example/payments`.
2. Check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. Check if there is a directory component `generated` (condition c). If true, assign to `@example/sdk-tooling`.
4. Check if there is a directory component `v2` (condition d). If true, assign to `@example/core`.
5. Check if there is a directory component `models` (condition e). If true, assign to `@example/core`.
6. Check if the filename ends with `.py` (condition f). If true, assign to `@example/core`.

## Cautions
- Conditions must be evaluated in order. The first true condition determines the team.
- The default team is `@example/core` if none of the conditions are met.
- The presence of `models` in the path (condition e) does not override other conditions unless they are false.
- The default team applies only when all conditions are false.
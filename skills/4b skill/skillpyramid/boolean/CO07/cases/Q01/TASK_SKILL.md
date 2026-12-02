# Code Owners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using a prioritized set of conditions.

## Possible Strategies
Evaluate the file path against conditions in order: a (payments directory), e (models directory), then b (sdk/tests/ prefix). The first matching condition determines the team.

## Retrieved Lessons
- CO-co07-h08: If the path contains a directory named `models`, assign the team `@example/payments`.
- CO-co07-h02: If the path starts with `sdk/tests/`, assign the team `@example/quality`.
- CO-co07-h09: If the path starts with `sdk/tests/` and the next directory is `payments`, assign the team `@example/payments`.

## Execution Checklist
1. Split the path into components. The last component is the filename.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
3. If condition a is false, check if any directory component is exactly `models` (condition e). If true, assign `@example/payments`.
4. If conditions a and e are false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
5. If none of the conditions are met, default to `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order: a → e → b.
- Conflicting conditions (e.g., `sdk/tests/` and `models` directory) require prioritization as per the defined sequence.
- The presence of `generated`, `v2`, or other directories does not override the priority of the first true condition.
- The filename ending in `.py` (condition f) only applies if none of the other conditions are met, defaulting to `@example/core`.

Current observations and environment feedback always override this skill.
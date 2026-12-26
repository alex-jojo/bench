# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy. The path is analyzed according to specific conditions to assign the correct team label.

## Possible Strategies
1. Split the file path into components and check for matching conditions in order: a (payments directory), b (tests directory), c (generated directory), d (v2 directory), e (models directory), or default.
2. Use the first true condition to assign the corresponding team. If none apply, use the default team.

## Retrieved Lessons
- **Condition a (payments directory):** Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If true, assign `@example/payments`.
- **Condition c (generated directory):** Check if any directory component is `generated`. If true, assign `@example/sdk-tooling` (based on shared logic).
- **Default team:** Use `@example/core` if no conditions are met.

## Execution Checklist
- Split the file path into components.
- Check if the path starts with `sdk/src/payments/` (condition a). If true, return `@example/payments`.
- If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, return `@example/quality`.
- If conditions a and b are false, check for any directory component exactly `generated` (condition c). If true, return `@example/sdk-tooling`.
- If conditions a, b, and c are false, check for any directory component exactly `v2` (condition d). If true, return `@example/core`.
- If conditions a, b, c, and d are false, check for any directory component exactly `models` (condition e). If true, return `@example/core`.
- If none of the conditions are met, use the default team `@example/core`.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e).
- The presence of `generated`, `v2`, or `models` in any directory component does not override condition a if it is met.
- The filename ending in `.py` (condition f) is irrelevant for this file path.
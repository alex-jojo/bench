# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the following conditions in order:
1. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
2. **Condition b**: The path starts with `sdk/tests/`.
3. **Condition c**: A directory component is exactly `generated`.

If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/payments` when met.
- **Condition c** (directory component is `generated`) maps to `@example/core` when met.
- **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) maps to `@example/payments` when met.

## Execution Checklist
1. **Check Condition a**: Does the path contain a directory immediately after `sdk/src/` or `sdk/tests/` that is exactly `payments`?
   - If yes, assign team `@example/payments`.
   - If no, proceed to next condition.
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If yes, assign team `@example/payments`.
   - If no, proceed to next condition.
3. **Check Condition c**: Does the path contain a directory component that is exactly `generated`?
   - If yes, assign team `@example/core`.
   - If no, default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order. Conflicting examples may require re-evaluation of condition priority.
- The presence of `models` in the directory hierarchy does not override condition b unless explicitly stated in the rules.
- Ensure the path is analyzed correctly for all directory components, including those at deeper levels.
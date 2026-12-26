# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership label based on the file path using priority conditions and a default fallback.

## Possible Strategies
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to @example/payments.
2. **Check condition b**: If the path starts with `sdk/tests/` but doesn't meet condition a, assign to @example/quality.
3. **Check condition c**: If the path contains `generated`, `v2`, or `models` at any depth, assign to @example/sdk-tooling.
4. **Default**: If none of the above conditions are met, assign to @example/core.

## Retrieved Lessons
- **team-ownership-rules**: Uses priority conditions (a > b > c) and a default fallback to ensure consistent team assignment based on path structure.

## Execution Checklist
- **Check condition a**: Verify the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
- **Check condition b**: If condition a fails, check if the path starts with `sdk/tests/`.
- **Check condition c**: If conditions a and b fail, check for `generated`, `v2`, or `models` in any directory level.
- **Default**: If all conditions fail, assign to @example/core.

## Cautions
- Conditions are evaluated in strict priority order (a > b > c). Ensure the path structure follows the defined rules.
- The filename extension (e.g., `.ts`, `.py`) is irrelevant to the conditions.
- The presence of `v2` or `models` in the path does not override condition a if it is met.

Current observations and environment feedback always override this skill.
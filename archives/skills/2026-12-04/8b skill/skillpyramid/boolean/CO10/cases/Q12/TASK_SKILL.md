# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path matches condition a (payments module) by verifying the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b)
3. If conditions a and b are not met, check if any directory component is `generated`, `v2`, or `models` (condition c/d/e)
4. If none of the above conditions are met, default to `@example/core`

## Retrieved Lessons
- Condition b (sdk/tests/) takes priority over condition a (payments module) for test files
- Generated/v2/models directories (condition c/d/e) map to `@example/sdk-tooling`
- .py files (condition f) are only considered if no higher-priority conditions apply

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, assign `@example/quality`
- If not, check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → if yes, assign `@example/payments`
- If not, check for `generated`, `v2`, or `models` directories at any depth → if found, assign `@example/sdk-tooling`
- If none of the above, default to `@example/core`

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- The default (`@example/core`) only applies if all conditions fail
- .py files are only considered if no higher-priority conditions apply

Current observations and environment feedback always override this skill.
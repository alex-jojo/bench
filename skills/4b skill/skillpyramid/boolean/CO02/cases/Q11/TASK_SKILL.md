# determine-team-from-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on repository-specific rules involving directory structure and file extensions.

## Possible Strategies
Evaluate the file path against a set of prioritized conditions related to directory structure and file type, then map the result to the appropriate team label.

## Retrieved Lessons
- **CO-co02-h20**: Delegates team ownership determination for test files in the `sdk/tests/payments/` directory using a shared core logic skill.
- **CO-co02-h06**: Uses shared payments logic for test files under `sdk/tests/` directories.
- **CO-co02-h10**: Delegates to shared payments-core-logic for paths starting with `sdk/tests/`.

## Execution Checklist
1. **Check if the path starts with `sdk/tests/` (condition b)**: The file path `sdk/tests/payments/v2/custom/models/refund.test.ts` starts with `sdk/tests/`, satisfying condition b.
2. **Check if the directory immediately after `sdk/tests/` is `payments` (condition a)**: The directory after `sdk/tests/` is `payments`, satisfying condition a.
3. **Check for presence of `generated`, `v2`, or `models` directories (conditions c, d, e)**: The path includes `v2` and `models`, but condition b (path starts with `sdk/tests/`) takes precedence.
4. **Use default if none of the above conditions apply**: Not applicable here as condition b is satisfied.

## Cautions
- Ensure the path is parsed correctly and conditions are evaluated in order of priority.
- Avoid conflicts between overlapping conditions.
- The default team (`@example/core`) is used only if none of the conditions are met.
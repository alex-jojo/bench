# Code Owners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership based on the file path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) and assign to `@example/payments`.
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b) and assign to `@example/quality`.
3. If neither a nor b apply, check for `generated`, `v2`, or `models` directories (conditions c, d, e) and assign accordingly.
4. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co03-h13**: Assigns test files in `sdk/tests/payments/...` to `@example/payments`.
- **CO-co03-h03**: Uses `payments-module-logic` for test files in `sdk/tests/payments/...`.
- **co-co03-h19-revised**: Handles `generated` directories with `payments-module-logic` for overlapping paths.

## Execution Checklist
1. Split the path into components and check for `payments` directory after `sdk/tests/` (condition a).
2. If condition a is true, assign to `@example/payments`.
3. If condition a is false, check if the path starts with `sdk/tests/` (condition b).
4. If condition b is true, assign to `@example/quality`.
5. If neither a nor b apply, check for `generated`, `v2`, or `models` directories (conditions c, d, e).
6. If none of the above, default to `@example/core`.

## Cautions
- Ensure the `payments` directory is checked before other conditions.
- Verify that `generated`, `v2`, and `models` directories are evaluated only if a or b do not apply.
- Confirm that the filename extension (`.py` in this case) is not used for team assignment as per the rules.
- Always prioritize the first matching condition in the order defined.
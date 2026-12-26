# Payments Team Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for files in the `sdk/src/payments/` directory structure by checking for the presence of the "payments" directory immediately after `sdk/src/` or `sdk/tests/`.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a). If true, assign `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If conditions a and b are false, check for the presence of `generated` (condition c), `v2` (condition d), or `models` (condition e) directories. Assign teams based on these conditions.
4. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **payments-module-identifier**: Identifies the team when the "payments" directory is immediately after `sdk/src/` or `sdk/tests/`.
- **CO-co11-h06**: Prioritizes the "payments" directory over deeper components like `v2` or `generated`.
- **CO-co11-h14**: Uses the `payments-module-identifier` for paths starting with `sdk/src/payments/`.
- **CO-co11-h15**: Validates that the "payments" directory takes precedence over deeper directories.

## Execution Checklist
1. Split the file path into components. The path is `sdk/src/payments/v1/custom/models/refund.py`.
2. Check if the directory immediately after `sdk/src/` is `payments` (condition a). This is true, so assign `@example/payments`.
3. Ignore deeper directories like `v1`, `custom`, `models` as they do not override condition a.
4. Confirm the path starts with `sdk/src/payments/`, satisfying condition a.

## Cautions
- Conditions c, d, and e (generated, v2, models) only apply if condition a is false.
- The "payments" directory must be the immediate child of `sdk/src/` or `sdk/tests/` for condition a to take precedence.
- The default team (`@example/core`) is only used if none of the conditions are met.
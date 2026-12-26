# Payments Team Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file based on its path, prioritizing the `payments` directory immediately after `sdk/src/` or `sdk/tests/`.

## Possible Strategies
1. Split the file path into components and check conditions in order: 
   - Condition a: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - If a is true, assign `@example/payments`.
   - If a is false, check condition b (path starts with `sdk/tests/`).
   - If b is false, check for `generated`, `v2`, or `models` directories (conditions c-d-e).
   - If none apply, default to `@example/core`.

## Retrieved Lessons
- **payments-module-identifier**: Prioritizes `payments` directory immediately after `sdk/src/` or `sdk/tests/` for team assignment.
- **CO-co11-h06**: Validates that `payments` directory takes precedence over deeper components like `v2` or `models`.
- **CO-co11-h15**: Confirms that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` directly map to `@example/payments`.

## Execution Checklist
- Split the path into components: `sdk/src/payments/v1/custom/codecs/refund_codec.py`
- Check if the directory immediately after `sdk/src/` is `payments` → **Yes** (`payments` is the immediate child of `sdk/src/`).
- Assign team `@example/payments` (condition a is true, no deeper directories override this).
- Ignore deeper directories like `v1`, `custom`, or `codecs` as per priority rules.

## Cautions
- Ensure the `payments` directory is the immediate child of `sdk/src/` or `sdk/tests/` for condition a to apply.
- Do not override condition a with deeper directories like `v2` or `models`.
- If the path starts with `sdk/tests/`, condition b takes precedence over a.
- Filename ending with `.py` (condition f) is only relevant if conditions a-e are all false.
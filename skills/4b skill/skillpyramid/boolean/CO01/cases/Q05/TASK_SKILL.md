# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. Check if the path starts with `sdk/tests/` (condition b). If true, check deeper directory structure for other conditions.
3. Check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. Check for a `v2` directory (condition d). If true, assign `@example/core`.
5. Check for a `models` directory (condition e). If true, assign `@example/core`.
6. Check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. If none of the conditions apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h20**: Paths starting with `sdk/tests/` (e.g., `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`) map to `@example/quality` if condition a is not met.
- **CO-co01-h19**: The path `sdk/tests/payments/v2/custom/models/refund.test.ts` satisfies condition a (directory after `sdk/tests/` is `payments`) and thus maps to `@example/payments`.
- **CO-co01-h09**: Delegates path analysis to the shared skill when the path starts with `sdk/tests/`.

## Execution Checklist
- **Check path structure**: Split the path into components. The last component is the filename.
- **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
- **Condition b**: If the path starts with `sdk/tests/`, check deeper directories for other conditions.
- **Condition c**: If any directory component is `generated`, assign `@example/sdk-tooling`.
- **Condition d**: If any directory component is `v2`, assign `@example/core`.
- **Condition e**: If any directory component is `models`, assign `@example/core`.
- **Condition f**: If the filename ends with `.py`, assign `@example/core`.
- **Default**: If none of the conditions apply, assign `@example/core`.

## Cautions
- Conditions must be checked in the specified order (a → b → c → d → e → f).
- Ensure the path is split correctly and conditions are applied as per rules.
- The default team (`@example/core`) applies only if none of the conditions are met.
- Current observations and environment feedback always override this skill.
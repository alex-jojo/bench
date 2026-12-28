# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality` or `@example/core` based on deeper directory structure.
2. If condition b is not met, check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
3. If condition a is not met, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. If condition c is not met, check for a `v2` directory (condition d). If true, assign `@example/core`.
5. If condition d is not met, check for a `models` directory (condition e). If true, assign `@example/core`.
6. If none of the above conditions are met, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. If all conditions are false, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h20**: The path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies condition b (path starts with `sdk/tests/`), which maps to `@example/quality`.
- **CO-co01-h19**: The path `sdk/tests/payments/v2/generated/models/refund.test.ts` satisfies condition a (directory after `sdk/tests/` is `payments`), which maps to `@example/payments`.
- **CO-co01-h04**: The path `sdk/tests/payments/v2/generated/models/refund.test.ts` contains a `generated` directory, which maps to `@example/sdk-tooling`.

## Execution Checklist
- **Check if the path starts with `sdk/tests/`**: The path `sdk/tests/payments/v2/generated/models/refund.test.ts` starts with `sdk/tests/`, satisfying condition b.
- **Check if the directory immediately after `sdk/tests/` is `payments`**: The directory after `sdk/tests/` is `payments`, satisfying condition a.
- **Check for `generated`, `v2`, or `models` directories**: The path contains `generated`, `v2`, and `models` directories, but condition a takes precedence.
- **Check if the filename ends with `.py`**: The filename ends with `.ts`, so condition f is not met.
- **Default to `@example/core`**: If none of the conditions are met, default to `@example/core`.

## Cautions
- Conditions must be evaluated in strict order: a > b > c/d/e > f.
- Overlapping conditions (e.g., `generated` and `v2`) are resolved by the priority of the first matching condition.
- The default team (`@example/core`) applies only if none of the conditions are met.
- The path `sdk/tests/payments/v2/generated/models/refund.test.ts` satisfies condition a (directory after `sdk/tests/` is `payments`), so the team is `@example/payments`.
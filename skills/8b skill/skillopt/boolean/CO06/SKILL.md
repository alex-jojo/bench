

## Condition Evaluation Order
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a) → select @example/payments
2. If a is false, check if path starts with `sdk/tests/` (condition b) → select @example/quality
3. If b is false, check for any occurrence of `generated`, `v2`, or `models` in directory components (conditions c/d/e) → select @example/sdk-tooling
4. If all above are false, check if filename ends with `.py` (condition f) → select @example/core

## Directory Component Mapping
- `models` (e) → `@example/quality`
- `v2` (d) → `@example/sdk-tooling`
- `generated` (c) → `@example/sdk-tooling`

## Condition a
Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. This determines the module from the directory alone, ignoring filename and later `payments` directories.

## Condition b
Check if the path starts with `sdk/tests/`. This takes precedence over other conditions when true.

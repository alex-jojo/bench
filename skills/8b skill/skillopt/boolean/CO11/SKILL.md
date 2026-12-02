

## Condition Order
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → @example/payments
2. Check if path starts with `sdk/tests/` → @example/quality
3. Check for any directory component being `generated`, `v2`, or `models` → @example/sdk-tooling
4. Default (filename ends with `.py`) → @example/core

## Pattern Mapping
- `sdk/src/payments/`/`sdk/tests/payments/` → @example/payments
- `sdk/tests/` → @example/quality
- `generated/`, `v2/`, or `models/` in any directory → @example/sdk-tooling
- `.py` files → @example/core

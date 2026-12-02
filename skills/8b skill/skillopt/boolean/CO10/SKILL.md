

## Condition Evaluation Rules
1. Check if path starts with `sdk/tests/` → assign @example/sdk-tooling
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → assign @example/payments
3. Check for any occurrence of `generated`, `v2`, or `models` in directories → assign @example/quality
4. Default (filename ends with `.py` or no matching conditions) → assign @example/core

## Path Component Analysis
- Split path into components
- Identify all directory components
- Check for exact matches in specified order
- Handle filename extensions separately with rule f

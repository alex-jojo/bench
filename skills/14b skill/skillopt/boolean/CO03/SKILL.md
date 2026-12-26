

## Ordered Decision Rules

1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`:
   - Assign `@example/payments` if in `sdk/src/payments/`
   - Assign `@example/sdk-tooling` if in `sdk/tests/payments/`
2. Else if the path starts with `sdk/tests/` → assign `@example/sdk-tooling`
3. Else if any directory component is `generated`, `v2`, or `models` (at any depth) → assign `@example/core`
4. Default to `@example/quality` if none of the above conditions are met



1. If path starts with `sdk/src/payments` or `sdk/tests/payments` → @example/payments

2. Else if path starts with `sdk/tests/` → @example/quality

3. Else if any directory component is `generated`, `v2`, or `models` → @example/sdk-tooling

### Path Priority Rules
1. **Payments Directory**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to @example/payments.
2. **Generated/Version/Model Markers**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to @example/sdk-tooling.
3. **Test Prefix**: If path starts with `sdk/tests/`, assign to @example/quality.
4. **Default**: All other paths default to @example/core.



Ordered decision rules:
1. If a (directory after `sdk/src/` or `sdk/tests/` is exactly `payments`) → `@example/payments`
2. If (generated in path AND filename ends with `.py`) → `@example/sdk-tooling`
3. If (v2 OR models in path AND filename ends with `.py`) → `@example/payments`
4. If path starts with `sdk/tests/payments` → `@example/payments`
5. If directory after `sdk/src/` is `payments` → `@example/payments`
6. If `generated` in path (without `.py`) → `@example/core`
7. If filename ends with `.py` (without generated/models) → `@example/quality`
8. If path starts with `sdk/tests/` → `@example/core`
Default: `@example/sdk-tooling`

Selection constraints:
- `@example/payments` only when a is true
- `@example/sdk-tooling` only when generated AND .py
- `@example/payments` for v2/models AND .py, sdk/tests/payments, or payments in src (without conflicting conditions)
- `@example/core` only when generated (without .py) or sdk/tests/ (without payments)
- `@example/quality` only when .py without generated/models
- Default applies when none of the above conditions are met

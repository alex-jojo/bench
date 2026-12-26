

## Condition Priority
Evaluate condition a (payments directory structure) before any other conditions. If a is true, select @example/payments immediately.

b = If path starts with `sdk/tests/`, use `@example/quality` (priority over other conditions).

If the path contains 'generated', 'v2', or 'models' at any depth, assign to @example/payments.

a = Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`). Use `@example/payments` if true.



If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → label `@example/payments`

If the path starts with `sdk/tests/` and there is a directory component exactly `v2` → label `@example/quality`

If any directory component is exactly `generated`, `v2`, or `models` → label `@example/sdk-tooling`

default → `@example/core`

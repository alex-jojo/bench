

Ordered decisions:
1. If a (directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`) → label `@example/payments`.
2. Else if b (path starts with `sdk/tests/`) → label `@example/quality`.
3. Else if (c OR d OR e) (any directory component is `generated`, `v2`, or `models`) → label `@example/sdk-tooling`.
4. Else → default label `@example/core`.

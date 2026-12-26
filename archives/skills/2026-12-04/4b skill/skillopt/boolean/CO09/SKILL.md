

Evaluate conditions in order: a (payments), b (sdk/tests/), c (generated), d (v2 directory), e (models), f (.py). If none match, use default.

If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.

Check all directory components for exact matches to conditions c (generated), d (v2), e (models) at any depth.

If any directory component is `generated`, label is `@example/sdk-tooling`

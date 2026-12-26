

Ordered Decision Rules:
1. If **a** is true (directory after `sdk/src/` or `sdk/tests/` is `payments`) → label `@example/payments`.
2. If path starts with `sdk/tests/` and contains both `generated` and `v2` directories → label `@example/sdk-tooling`.
3. If path starts with `sdk/tests/` and the directory immediately after is not `payments` → label `@example/quality`.
4. If path contains `generated`, `v2`, or `models` at any depth and filename ends with `.py` → label `@example/sdk-tooling`.
5. If path contains `generated`, `v2`, or `models` at any depth and filename does not end with `.py` → label `@example/core`.
Default: label `@example/sdk-tooling`.

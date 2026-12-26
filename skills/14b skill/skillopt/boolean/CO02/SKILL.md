

Ordered Decision Rules:
1. If a (directory after `sdk/src/` or `sdk/tests/` is `payments`) → label `@example/payments`.
2. If b (path starts with `sdk/tests/`) AND (c/d/e exists at any depth) → label `@example/quality`.
3. If (c/d/e exists at any depth) AND f (filename ends with `.py`) → label `@example/sdk-tooling`.
Default: `@example/core` if all conditions fail.

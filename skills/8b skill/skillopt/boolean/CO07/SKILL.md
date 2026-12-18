

## Ordered decisions
1. If `a` is true (directory immediately after sdk/src/ or sdk/tests/ is exactly payments), choose `@example/payments`.
2. If `b` is true (path starts with sdk/tests/), choose `@example/quality`.
3. If `c`, `d`, `e`, or `f` is true (contains generated/v2/models or .py), choose `@example/core`.
Default: `@example/sdk-tooling`.

Condition a: directory immediately after sdk/src/ or sdk/tests/ is exactly payments

Condition b: path starts with sdk/tests/

Dependencies: a requires payments directory; b requires sdk/tests prefix; (c/d/e/f) requires generated/v2/models/.py in path

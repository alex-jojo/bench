

Ordered decisions:
1. If a (directory after sdk/src/sdk/tests is payments) → @example/payments
2. Else if b (path starts with sdk/tests) → @example/quality
3. Else if (c OR d OR e OR f) (any generated/v2/models directory or .py file) → @example/sdk-tooling
4. Else → @example/core

Selection: @example/payments if a, @example/quality if b, @example/sdk-tooling if (c OR d OR e OR f), @example/core otherwise

Dependencies: a = directory after sdk/src/sdk/tests is payments, b = path starts with sdk/tests, c/d/e = directory components, f = filename ends with .py

State transitions: path → evaluate a, then b, then c/d/e/f, default to core

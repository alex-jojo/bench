

Ordered decisions:
1. If path starts with `sdk/src/payments/` or `sdk/tests/payments/` (a), label is @example/payments
2. If path starts with `sdk/tests/` but not a (b), label is @example/quality
3. If path contains `generated`, `v2`, or `models` (c) and not a/b, label is @example/sdk-tooling
Default: @example/core

State transitions: if a is true → @example/payments; else if b is true → @example/quality; else if c is true → @example/sdk-tooling; else → @example/core

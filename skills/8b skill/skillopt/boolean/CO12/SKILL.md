

## Condition Mapping
1. If path contains 'sdk/tests/payments' (exact directory match), label @example/payments
2. If path starts with 'sdk/tests' but not 'sdk/tests/payments', label @example/quality
3. If any directory component is 'generated', label @example/core
4. Default: @example/sdk-tooling

## Priority Rules
Evaluate conditions in this order: 1) exact payments directory, 2) sdk/tests prefix, 3) generated directory, 4) default

## Condition Priority Rules
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → @example/payments
2. Check if path starts with `sdk/tests/` → @example/quality
3. Check if any directory component is `generated`, `v2`, or `models` → @example/sdk-tooling
4. Default to @example/core if none match

1. Check if directory immediately after sdk/src or sdk/tests is exactly 'payments' → label @example/payments

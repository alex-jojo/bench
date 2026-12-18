

Ordered decisions:
- If a (directory after sdk/src/sdk/tests is payments) → @example/core
- Else if b (path starts with sdk/tests) → @example/sdk-tooling
- Else if (c OR d OR e) (any generated/v2/models directory) → @example/payments
- Else if f (filename ends with .py) → @example/quality
- Default → @example/core

Dependencies:
- a: Split path on `/`, check directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
- b: Verify path starts with `sdk/tests/`
- c: Check for `generated` in any directory component
- d: Check for `v2` in any directory component
- e: Check for `models` in any directory component
- f: Confirm filename ends with `.py`

State transitions:
- When a is true: Set label to @example/core, ignore other conditions
- When b is true: Set label to @example/sdk-tooling, ignore other conditions
- When (c OR d OR e) is true: Set label to @example/payments, ignore other conditions
- When f is true: Set label to @example/quality, ignore other conditions

Selection:
- @example/core: Only when a is true
- @example/sdk-tooling: Only when b is true and a is false
- @example/payments: Only when (c OR d OR e) is true and a/b are false
- @example/quality: Only when f is true and all other conditions are false

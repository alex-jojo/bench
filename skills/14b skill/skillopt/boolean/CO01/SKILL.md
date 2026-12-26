

Ordered Decision Rules:
1. If a (directory immediately after sdk/src/ or sdk/tests/ is exactly payments) → label @example/payments
2. If b (path starts with sdk/tests/) → label @example/quality
3. If (c OR d OR e) (any directory component is generated/v2/models) → label @example/sdk-tooling
Default → label @example/core

Dependency Rules:
- Condition a requires checking the directory immediately after sdk/src/ or sdk/tests/
- Condition b requires checking the path prefix
- Conditions c/d/e require scanning all directory components for exact matches at any depth

State Transition Rules:
- When a is true: set label to @example/payments and terminate evaluation
- When b is true: set label to @example/quality and terminate evaluation
- When c/d/e is true: set label to @example/sdk-tooling and terminate evaluation
- When none are true: set label to @example/core

Selection Constraints:
- @example/payments is only valid when a is true
- @example/quality is only valid when b is true
- @example/sdk-tooling is only valid when c/d/e is true
- @example/core is only valid when all conditions are false

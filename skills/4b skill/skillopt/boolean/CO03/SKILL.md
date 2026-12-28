

## Priority Rules

Conditions are evaluated in this order:
1. Condition a (payments directory after sdk/src/tests)
2. Condition b (path starts with sdk/tests)
3. Condition c (generated directory component)
4. Condition d (v2 directory component)
5. Default (core)

a = (path starts with sdk/src/ AND directory immediately after is payments) OR (path starts with sdk/tests/ AND directory immediately after is payments)
Decision: If a is true, label is @example/payments

b = path starts with sdk/tests/
Decision: If b is true and a is false, label is @example/quality

c = any directory component is generated
Decision: If c is true and a/b are false, label is @example/sdk-tooling



Ordered decisions: 
- If a is true (directory after sdk/src/ is payments) → label @example/payments
- Else if b is true (path starts with sdk/tests/) → label @example/quality
- Else if c is true (directory component is generated) → label @example/sdk-tooling
- Else if d is true (directory component is v2) → label @example/core
- Else if e is true (directory component is models) → label @example/quality
- Else → label @example/core

Conditions are evaluated in order: a (sdk/src/payments), b (sdk/tests/), c (generated directory). If multiple conditions apply, the first true condition determines the label.

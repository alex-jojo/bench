

Ordered Decision Rules:
1. If b is true AND NOT a → label @example/sdk-tooling
2. If (c AND e) → label @example/sdk-tooling
3. If (d OR f) → label @example/core
4. If a is true AND NOT (c OR e) → label @example/payments
Default: @example/quality

Dependency Rules:
- Condition 1 (b) applies to sdk/tests/ paths outside payments.
- Condition 2 (c AND e) overrides a's @example/payments to @example/sdk-tooling.
- Condition 3 (d OR f) applies to v2 directories or .py files.
- Condition 4 (a) applies only when no generated/models directories exist.
- Default is @example/quality when none apply.

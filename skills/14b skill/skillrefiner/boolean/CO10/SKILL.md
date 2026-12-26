---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Evaluate path components in this order:

### Ordered Conditions
1. **(a AND (c OR d OR e) AND f)** → @example/sdk-tooling
   - *When the immediate 'payments' directory is under `sdk/src/` or `sdk/tests/` (a), and the path contains `generated` (c), `v2` (d), or `models` (e) at any depth, and the filename ends with `.py` (f).*

2. **a** → @example/payments
   - *If the immediate directory after `sdk/src/` or `sdk/tests/` is exactly `payments`.*

3. **b** → @example/quality
   - *If the path starts with `sdk/tests/`.*

4. **(c OR d OR e) AND f** → @example/sdk-tooling
   - *If the path contains `generated` (c), `v2` (d), or `models` (e) at any depth, and the filename ends with `.py` (f).*

### Default
- **@example/core**

## Key Observations
- **CO10/H06**: `a AND d AND e AND f` → @example/sdk-tooling (Condition 1)
- **CO10/H01**: `a AND d` (no f) → @example/payments (Condition 2)
- **CO10/H02**: `a AND b` → @example/quality (Condition 3 takes precedence over Condition 2)
- **CO10/H14**: `b AND f` → @example/sdk-tooling (Condition 4 overrides Condition 3)
- **CO10/H19**: `a AND c AND d AND f` → @example/sdk-tooling (Condition 1)
- **CO10/H18**: No conditions → @example/core (Default)
- **CO10/H03**: `a` → @example/payments (Condition 2 overrides Condition 3)
- **CO10/H08**: `a AND c AND d AND e` (no f) → @example/payments (Condition 2)

## Conflicts
- **CO10/H02 vs CO10/H03**: When both `a` and `b` are true, Condition 3 (b) may override Condition 2 (a) in test directories, but Condition 2 (a) takes precedence in src directories. This is unresolved due to conflicting episode outcomes.
- **CO10/H14**: Condition 4 overrides Condition 3 when `b` and `f` are true, indicating file type takes precedence over test directory classification.
---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Evaluate path components in this order:
1. **Condition b**: If path starts with `sdk/tests/` → label `@example/quality`.
2. **Condition (c OR d OR e) AND f**: If path contains `generated`/`v2`/`models` AND filename ends with `.py` → label `@example/sdk-tooling`.
3. **Condition a**: If directory after `sdk/src/` is `payments` → label `@example/payments`.
4. **Condition d**: If path contains `v2` → label `@example/payments`.
5. **Condition f**: If filename ends with `.py` → label `@example/core`.
6. **Default**: Label `@example/core`.

## Key Observations
- **CO02/H02**: `sdk/src/payments/v2/...` → `@example/payments` (condition a > d/f)
- **CO02/H05**: `sdk/src/orders/v2/...py` → `@example/payments` (condition d > f)
- **CO02/H17**: `sdk/src/payments/...py` → `@example/core` (condition f > a)
- **CO02/H16**: `generated/...py` → `@example/sdk-tooling` (condition c AND f)
- **CO02/H19**: `models/...ts` → `@example/core` (condition e > default)
- **CO02/H10**: `sdk/tests/...py` → `@example/quality` (condition b > f)

## Exceptions
- If `generated`/`v2`/`models` AND `.py`, use `@example/sdk-tooling`.
- If `v2` is present, prioritize `@example/payments` over `.py` unless `payments` directory is explicitly present.
- If `payments` directory is present, prioritize it over `.py` unless `.py` is explicitly checked last.

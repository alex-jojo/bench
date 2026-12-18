---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


## Rules
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`), assign to `@example/payments`. This takes precedence over other conditions.
2. **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models` (e.g., `generated/models/file.py` satisfies both `c` and `e`), assign to `@example/sdk-tooling`. This overrides `condition b` but is secondary to `condition a`.
3. **Condition b**: If the path starts with `sdk/tests/` (e.g., `sdk/tests/orders/`), assign to `@example/quality`. This is evaluated after `condition a` and `c/d/e`.
4. **Condition f**: If the filename ends with `.py`, assign to `@example/quality`. This is evaluated after `condition b`.
5. **Default**: If none of the above conditions are met, assign to `@example/core`.


## Key Observations
- **CO04/H09**: `sdk/tests/payments/...` (condition a) overrides `condition b` and `c/d/e`, confirming `@example/payments`.
- **CO04/H06**: `generated` directory (condition c) overrides `condition b`, confirming `@example/sdk-tooling`.
- **CO04/H03**: `sdk/tests/...` (condition b) without `c/d/e` confirms `@example/quality`.
- **CO04/H04**: `generated` directory (condition c) overrides `condition f`, confirming `@example/sdk-tooling`.
- **CO04/H19**: `sdk/tests/...` (condition b) without `c/d/e` confirms `@example/quality`.
- **CO04/H07**: `v2` directory (condition d) confirms `@example/sdk-tooling`.


## Examples
- `sdk/src/payments/file.py` → `@example/payments`
- `sdk/tests/orders/generated/file.py` → `@example/sdk-tooling`
- `sdk/tests/orders/file.py` → `@example/quality`
- `sdk/src/orders/file.py` → `@example/core`


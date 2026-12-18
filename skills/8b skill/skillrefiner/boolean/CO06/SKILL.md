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
1. **Condition 1**: If the path contains `generated`, `v2`, or `models` (any depth), assign to `@example/core`.
2. **Condition 2**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Condition 3**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
4. **Default**: If none of the above, assign to `@example/core`.


## Key Observations
- **CO06/H04**: `sdk/tests/` (condition 2) maps to `@example/quality`.
- **CO06/H14**: `sdk/src/payments` (condition 3) overrides `v2/models` (condition 1) due to evaluation order.
- **CO06/H08**: `sdk/tests/` (condition 2) maps to `@example/core` when `generated` is present (condition 1).
- **CO06/H09**: `sdk/tests/payments` (condition 3) maps to `@example/payments`.


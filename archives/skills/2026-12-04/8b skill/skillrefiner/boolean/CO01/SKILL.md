name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

---

### Condition Evaluation Order
1. **Payments directory (a)**: If the path contains `sdk/src/payments/` or `sdk/tests/payments/` as an immediate parent directory, assign to @example/payments. This overrides all other conditions.
2. **Test directories (b)**: If the path starts with `sdk/tests/`, assign to @example/quality. This applies only if no higher-priority conditions (like a) are met.
3. **Generated/v2/models (c/d/e)**: If the path contains `generated`, `v2`, or `models` at any depth, assign to @example/core. This overrides condition b but not condition a.
4. **Filename pattern (f)**: If the filename ends with `.py`, use this as a tiebreaker when multiple conditions apply.

### Default
If none of the above conditions are met, default to @example/core.
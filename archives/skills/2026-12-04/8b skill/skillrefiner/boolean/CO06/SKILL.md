name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Conditions
1. **Condition a**: If the path contains `sdk/src/payments/` or `sdk/tests/payments/` (exactly), map to @example/payments. This takes precedence over other conditions.
2. **Condition b**: If the path starts with `sdk/tests/`, map to @example/quality.
3. **Condition (c/d/e)**: If the path contains `generated`, `v2`, or `models` (at any depth), map to @example/sdk-tooling (for `generated`) or @example/core (for `models`). `v2` maps to @example/payments.

### Default
If none of the above apply, map to @example/payments.
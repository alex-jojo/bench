name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

### Conditions
1. If the path contains `sdk/src/payments/` or `sdk/tests/payments/` directory (condition a), team is @example/payments.
2. If path starts with `sdk/tests/` (condition b), team is @example/payments.
3. If any directory component is `generated` (c), `v2` (d), or `models` (e), team is @example/quality.
4. Default team is @example/core.

### Evaluation Order
Evaluate conditions in this order: a → b → c/d/e → default.
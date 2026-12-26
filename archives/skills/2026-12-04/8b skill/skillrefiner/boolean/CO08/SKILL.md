name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Conditions
1. If any directory component is `generated` (c) or `models` (e), assign to @example/sdk-tooling.
2. If the path is under `sdk/tests/payments` (a), assign to @example/payments.
3. If the path starts with `sdk/tests/` (b), assign to @example/quality.

### Default
If none of the above, assign to @example/core.
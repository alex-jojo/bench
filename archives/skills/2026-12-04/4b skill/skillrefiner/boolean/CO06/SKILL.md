name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

### Conditions
1. Check if the directory immediately after `sdk/src/` is `payments` (team @example/payments)
2. If not, check if any directory component is `models` (e), `v2` (d), or `generated` (c) at any depth (team @example/core if `generated`, @example/core if `models`/`v2`)
3. If not, check if the path starts with `sdk/tests/` (team @example/sdk-tooling)
4. If not, check if the filename ends with `.py` (team @example/core)
5. Default: @example/core
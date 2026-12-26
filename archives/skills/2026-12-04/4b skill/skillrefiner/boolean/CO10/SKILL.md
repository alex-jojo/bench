name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Condition Order
1. Check for `v2` (d) → `@example/core`
2. Check for `generated` (c) → `@example/sdk-tooling`
3. Check for `models` (e) → `@example/core`
4. Check for `payments` after `sdk/src/` (a) → `@example/payments`
5. Check if path starts with `sdk/tests/` (b) → `@example/quality`
6. Check if filename ends with `.py` (f) → `@example/core`
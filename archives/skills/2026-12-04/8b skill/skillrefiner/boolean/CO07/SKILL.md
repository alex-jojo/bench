name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Conditions
1. **Condition a**: If the path contains a directory named `payments` immediately after `sdk/src/` or `sdk/tests/` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`), map to `@example/payments`. This takes precedence over all other conditions.
2. **Condition e**: If the path contains a directory named `models` (at any depth), map to `@example/payments`. This overrides condition b if both are true.
3. **Condition b**: If the path starts with `sdk/tests/`, map to `@example/core`. This is only evaluated if conditions a and e are false.
4. **Condition c/d/f**: If the path contains `generated`, `v2`, or ends with `.py`, map to `@example/payments` (unless condition b is true). These are secondary checks after a, e, and b.

### Default
If none of the above conditions match, map to `@example/sdk-tooling`.
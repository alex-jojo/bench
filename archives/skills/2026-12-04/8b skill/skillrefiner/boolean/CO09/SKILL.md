name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Priority Rules
1. **Condition a**: If the path contains `sdk/src/payments/` or `sdk/tests/payments/` as the immediate directory after `sdk/src/` or `sdk/tests/`, assign to @example/payments (overrides all other conditions)
2. **Condition b**: If the path starts with `sdk/tests/` but does not match condition a, assign to @example/quality
3. **Conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth) but does not match condition a/b, assign to @example/sdk-tooling
4. **Default**: All other paths default to @example/core


### Evaluation Order
Conditions are evaluated in sequence. The first matching condition determines the team. Condition a always takes precedence over b/c/d/e.
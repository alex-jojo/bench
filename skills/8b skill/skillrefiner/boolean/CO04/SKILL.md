name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Condition Order
1. **Condition a**: If the path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/', assign @example/payments (overrides all other conditions)
2. **Condition b**: If path starts with 'sdk/tests/', assign @example/quality
3. **Condition c/d/e**: If path contains 'generated', 'v2', or 'models' directories (at any depth), assign @example/sdk-tooling
4. **Default**: If none apply, assign @example/core


### Priority Rules
- Condition a always takes precedence over conditions b/c/d/e/f
- Filename extensions (.py) are irrelevant to directory-based routing
- Nested 'payments' directories do not override condition a


### Guardrails
- Never assign @example/payments if condition a is not explicitly satisfied
- Never use filename extensions to override directory structure decisions
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Condition Order
1. **Check for 'generated', 'v2', or 'models' directories (c/d/e)**: Map to @example/core regardless of other conditions.
2. **Check for 'payments' directory (a)**: Map to @example/quality.
3. **Check for 'sdk/tests/' prefix (b)**: Map to @example/sdk-tooling.
4. **Default**: @example/sdk-tooling


### Priority Rules
- Paths containing 'generated', 'v2', or 'models' directories take precedence over other conditions.
- 'payments' directories (condition a) map to @example/quality unless overridden by condition c/d/e.
- 'sdk/tests/' paths (condition b) map to @example/sdk-tooling unless overridden by condition c/d/e.


### Notes
- Conditions are evaluated in strict order: c/d/e → a → b → default.
- Ensure 'generated', 'v2', or 'models' directories are prioritized to avoid incorrect team assignments.
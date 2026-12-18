---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

## Rules
1. **Condition a (payments directory):** If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. This takes precedence over all other conditions.
2. **Condition c/d/e (generated/v2/models):** If any of these directories appear at any depth in the path, assign to `@example/core`. This overrides conditions b and f.
3. **Condition b (sdk/tests/):** If the path starts with `sdk/tests/`, assign to `@example/quality`. This overrides condition f but is secondary to a and c/d/e.
4. **Default:** If none of the above apply, assign to `@example/sdk-tooling`.



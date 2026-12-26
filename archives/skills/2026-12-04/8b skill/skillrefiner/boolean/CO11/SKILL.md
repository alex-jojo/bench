name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Conditions
1. **Payments Directory (a):** If the path contains `payments` as an immediate subdirectory of `sdk/src/` or `sdk/tests/`, assign to `@example/payments`.
2. **SDK-Tooling Directories (c/d/e):** If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
3. **Tests Prefix (b):** If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **Default:** If none of the above, assign to `@example/core`.

### Evaluation Order
Conditions are evaluated in strict order: **a → c/d/e → b → default**. Once a condition is met, subsequent conditions are ignored.

### Key Mapping
- `payments` directory → `@example/payments`
- `generated`, `v2`, or `models` directories → `@example/sdk-tooling`
- `sdk/tests/` prefix → `@example/quality`
- Default → `@example/core`
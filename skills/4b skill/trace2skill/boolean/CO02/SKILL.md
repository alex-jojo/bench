---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path into components. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments`.
2. Else, check if the path starts with `sdk/tests/`. If true, assign `@example/quality`.
3. Else, check for any directory component exactly `generated`, `v2`, or `models` at any depth. If any match, assign `@example/core`.
4. Else, check if the filename ends with `.py`. If true, assign `@example/core`.
5. Default to `@example/core` if none of the above conditions are met.

## Repository Evidence
Use observations from this repository to guide the choice.

1. **Condition Order**: Evaluate conditions in this sequence: a → b → (c/d/e) → f. Use the first true condition; default to `@example/core` if all are false.
2. **Directory Verification**: For condition a, confirm the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. For c/d/e, check any directory component, not just immediate parents.
3. **Prioritization**: Condition a (payments directory) takes precedence over other conditions. Condition b (sdk/tests/) overrides all other conditions if met.
4. **Default Rule**: If none of the conditions a, b, c/d/e are satisfied, use `@example/core` if the filename ends with `.py`, otherwise `@example/core` (as per problem's default).

## References
Consult a linked note when applicable to the current path.

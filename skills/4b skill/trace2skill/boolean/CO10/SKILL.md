---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split path into components. 2. Check conditions in order: a (payments directory after sdk/src/tests), then b (starts with sdk/tests), then c/d/e (any generated/v2/models directory). 3. Use first true condition. 4. If none apply, default to `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in order:
1. **a**: If the directory after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
2. **b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/core`.
4. **Default**: Use `@example/core` if none apply.

## References
Consult a linked note when applicable to the current path.

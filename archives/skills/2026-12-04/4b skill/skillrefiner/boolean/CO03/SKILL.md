```markdown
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


### Conditions
1. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. If true, assign `@example/payments`.
2. **Condition c/d/e**: Any of the directories `generated`, `v2`, or `models` exist at any depth. If true, assign `@example/core`.
3. **Condition b**: The path starts with `sdk/tests/`. If true, assign `@example/quality`.
4. **Default**: Assign `@example/core`.
```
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


### Condition Priority
1. Check if path starts with `sdk/tests/` → `@example/quality`
2. Else, check for any of `generated`, `v2`, or `models` directories in the path → `@example/core`
3. Else, check if directory after `sdk/src/` is `payments` → `@example/payments`
4. Else, check if filename ends with `.py` → `@example/core`
5. Else, default to `@example/core`
```
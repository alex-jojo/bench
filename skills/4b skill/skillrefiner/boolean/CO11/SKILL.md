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


### Condition Order
1. Check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for `generated` (condition c)
4. Check for `v2` (condition d)
5. Check for `models` (condition e)
6. Check if the filename ends with `.py` (condition f)

### Default
Use the default team if none of the conditions are met.
```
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
1. Check if a directory component is 'generated' (c)
2. Check if a directory component is 'v2' (d)
3. Check if a directory component is 'models' (e)
4. Check if the directory after 'sdk/src/' or 'sdk/tests/' is 'payments' (a)
5. Check if the path starts with 'sdk/tests/' (b)
6. Check if the filename ends with '.py' (f)

### Default
Use '@example/core' when none of the above conditions apply.
```
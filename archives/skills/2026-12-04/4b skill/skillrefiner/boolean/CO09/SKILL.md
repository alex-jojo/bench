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

### Condition Evaluation Order
1. Check if path starts with `sdk/tests/` (condition b)
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
3. Check if a directory component is `generated` (condition c)
4. Check if a directory component is `v2` (condition d)
5. Check if a directory component is `models` (condition e)
6. Check if filename ends with `.py` (condition f)

### Team Mapping
- Conditions a, c, d, e, f: @example/payments
- Condition b: @example/quality
- Default: @example/core
```
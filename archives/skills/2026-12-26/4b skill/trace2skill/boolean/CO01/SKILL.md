---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign `@example/payments`. 2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`. 3. If not, look for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e). Use the first matching condition. 4. If none apply, check if the filename ends with `.py` (condition f). If true, assign `@example/core`. 5. Default: `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Conditions are evaluated in this order:
1. **a**: Directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. **b**: Path starts with `sdk/tests/`
3. **c/d/e**: Any directory component is `generated`, `v2`, or `models`
4. **f**: Filename ends with `.py`
If none apply, use the default team `@example/core`.

## References
Consult a linked note when applicable to the current path.

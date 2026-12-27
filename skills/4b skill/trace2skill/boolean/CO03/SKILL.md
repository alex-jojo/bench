---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check condition a first: if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, select `@example/payments`.
2. If condition a is not satisfied, check for deeper directories matching condition d (`v2`), c (`generated`), or e (`models`) in any depth.
3. If none apply, use the default `@example/core` if the filename ends with `.py` (condition f).

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Mapping
- **a**: If the path starts with `sdk/src/` or `sdk/tests/` and the immediate next directory is exactly `payments`, map to `@example/payments`.
- **b**: If the path starts with `sdk/tests/`, map to `@example/quality`.
- **c/d/e**: If any directory component is `generated`, `v2`, or `models`, map to `@example/sdk-tooling`.
- **Default**: If none of the above, map to `@example/core`.

## References
Consult a linked note when applicable to the current path.

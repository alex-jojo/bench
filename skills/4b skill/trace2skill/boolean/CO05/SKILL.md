---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check condition a: if path starts with `sdk/src/payments/` or `sdk/tests/payments/`, return `@example/payments`. 2. If not, check condition b: if path starts with `sdk/tests/`, return `@example/quality`. 3. Else, check conditions c/d/e (any directory component is `generated`, `v2`, or `models`). 4. If none apply, check condition f: if filename ends with `.py`, return `@example/core`. 5. Default: return `@example/core` if all conditions fail.

## Repository Evidence
Use observations from this repository to guide the choice.

1. **Condition Order**: Check condition a first: if path starts with `sdk/src/` or `sdk/tests/` and next directory is `payments`, assign `@example/payments`. For paths starting with `sdk/tests/`, verify the next directory is `payments` before applying condition b.
2. **Condition b**: If path starts with `sdk/tests/`, use `@example/quality` as default, but only after confirming condition a is false.
3. **Conditions c/d/e**: Search all directory components at any depth for `generated`, `v2`, or `models`. If found, assign `@example/core`.
4. **Default**: Use `@example/core` if none of the conditions are met.
5. **Generated Directories**: Do not override condition a even if deeper directories contain `generated`, `v2`, or `models`.

## References
Consult a linked note when applicable to the current path.

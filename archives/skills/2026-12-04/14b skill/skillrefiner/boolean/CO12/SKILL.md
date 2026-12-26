---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository using strict evaluation order.

## Routing Procedure
Evaluate path conditions in this strict sequence:
1. Check if directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for any occurrence of `generated`, `v2`, or `models` directories (conditions c/d/e)

Select the first matching team based on this priority order. If no conditions match, use default.

## Rules
- If a AND f (.py file), assign @example/quality
- If d (v2) AND e (models), assign @example/sdk-tooling
- If b (sdk/tests/) AND any of c/d/e/f, assign @example/core

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.
---

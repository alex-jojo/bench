---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

Evaluate the path against conditions in order:
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
2. Otherwise, split the path into components and check for:
   - condition a (directory after `sdk/src/` or `sdk/tests/` is `payments`)
   - condition c (directory contains `generated`)
   - condition d (directory contains `v2`)
   - condition e (directory contains `models`)
3. If none match, use the default team `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Split the path on "/". The last component is the filename.
a = Directory after `sdk/src/` or `sdk/tests/` is exactly `payments`.
b = Path starts with `sdk/tests/`.
c, d, e = Any directory component is `generated`, `v2`, or `models`.
f = Filename ends with `.py`.

Evaluate conditions in order:
1. **a**: Directory after `sdk/src/` or `sdk/tests/` is `payments` → `@example/payments`
2. **b**: Path starts with `sdk/tests/` → `@example/quality`
3. **c/d/e**: Any directory component is `generated`, `v2`, or `models` → `@example/core`
4. **f**: Filename ends with `.py` → `@example/core`
5. Default: `@example/core` when none apply

## References
Consult a linked note when applicable to the current path.

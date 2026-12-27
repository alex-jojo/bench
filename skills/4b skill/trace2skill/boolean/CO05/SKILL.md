---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If not, check for any directory component matching `generated` (c), `v2` (d), or `models` (e) at any depth. Use the first matching condition.
4. If none apply, check if the filename ends with `.py` (f). If true, assign `@example/core`.
5. If none of the above, use the default `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Split the path on `/`. The last component is the filename.
a = The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Both `sdk/src/payments/` and `sdk/tests/payments/` satisfy a. Determine the module from this directory alone.
b = The path starts with `sdk/tests/`.
c = A directory component is exactly `generated`.
d = A directory component is exactly `v2`.
e = A directory component is exactly `models`.
f = The filename ends with `.py`.

Prioritize a > b > c/d/e > f > default.

## References
Consult a linked note when applicable to the current path.

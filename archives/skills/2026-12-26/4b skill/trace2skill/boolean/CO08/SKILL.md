---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, select `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, select `@example/quality`.
3. If neither a nor b apply, check if any directory component is `generated` (c), `v2` (d), or `models` (e) at any depth. Use the first matching condition.
4. If none of the above, use the default `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in strict order:
1. Check condition a first: the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Assign `@example/payments`.
2. If a is false, check condition b: path starts with `sdk/tests/`. Assign `@example/quality`.
3. If b is false, check for `generated` (c), `v2` (d), or `models` (e) at any depth. Assign `@example/sdk-tooling` for `generated`, `@example/core` for `v2` or `models`.
4. If none apply, default to `@example/core`.

## References
Consult a linked note when applicable to the current path.

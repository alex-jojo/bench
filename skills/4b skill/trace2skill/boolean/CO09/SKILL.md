---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

Evaluate the path against these conditions in order:
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. If the path starts with `sdk/tests/`, assign `@example/quality`.
3. If any directory component is `generated`, use `@example/sdk-tooling`.
4. If any directory component is `v2` or `models`, use `@example/core`.
5. If the filename ends with `.py`, use `@example/core`.
6. Default: `@example/core` if none of the above apply.

## Repository Evidence
Use observations from this repository to guide the choice.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a) → `@example/payments`
2. If not, check if the path starts with `sdk/tests/` (condition b) → `@example/quality`
3. If not, check for any directory component that is `generated` (c), `v2` (d), or `models` (e) at any depth. Use `@example/sdk-tooling` for `generated`, `@example/core` for `v2` or `models`
4. If none apply, check if the filename ends with `.py` (condition f) → `@example/core`
5. Default to `@example/core` if none of the above conditions are met.

## References
Consult a linked note when applicable to the current path.

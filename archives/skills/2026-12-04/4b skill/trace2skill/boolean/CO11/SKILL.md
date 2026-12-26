---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, select `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, select `@example/quality`.
3. If not, inspect all directory components (at any depth) for `generated`, `v2`, or `models` (conditions c/d/e). If any are found, select `@example/sdk-tooling` for `generated`, `@example/core` for `v2` or `models`.
4. If none of the above conditions are met, check if the filename ends with `.py` (condition f). If true, select `@example/core`.
5. Default: select `@example/core` if none of the above apply.

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in order: first check if `a` (payments directory after sdk/src/tests) applies, then `b` (starts with sdk/tests), then `c` (any generated directory), `d` (any v2 directory), `e` (any models directory). For `c/d/e`, directories may appear at any depth. Use the first matching condition; if none, default to `@example/core`.

## References
Consult a linked note when applicable to the current path.

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign `@example/payments`.
2. Else if the path starts with `sdk/tests/` (condition b) AND contains `generated`, `v2`, or `models` (conditions c/d/e), assign `@example/sdk-tooling`.
3. Else if the path starts with `sdk/tests/` (condition b) AND contains no `generated`, `v2`, or `models`, assign `@example/quality`.
4. Else if the filename ends with `.py` (condition f), assign `@example/core`.
5. Default to `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

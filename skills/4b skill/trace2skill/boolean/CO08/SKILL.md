---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, select `@example/payments`.
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b). If true, select `@example/quality`.
3. If conditions a/b are not met, look for any occurrence of `generated`, `v2`, or `models` in directories at any depth (conditions c/d/e). Use `@example/core` if none match.
4. If none of the above apply, check if the filename ends with `.py` (condition f). Use `@example/core` unless overridden.
5. Default: If none apply, use `@example/sdk-tooling`.

## Repository Evidence
Use observations from this repository to guide the choice.

Conditions are evaluated in strict order: a (payments directory after sdk/src or tests) → b (path starts with sdk/tests) → c/d/e (generated, v2, models) → f (filename ends with .py). Always check the root directory prefix first (sdk/src/ or sdk/tests/) before applying condition b. If the path starts with sdk/src/, proceed to check conditions a, c, d, or e. If not, condition b is false. Scan all directory components for 'generated', 'v2', or 'models' to apply conditions c, d, or e. Ensure conditions are evaluated in order (a → b → c/d/e → f) to select the correct team.

## References
Consult a linked note when applicable to the current path.

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, select `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, select `@example/quality`.
3. If conditions a and b are false, scan all directory components at any depth for `generated` (c), `v2` (d), or `models` (e). Apply the first matching condition.
4. If none apply, use the default `@example/core` if the filename ends with `.py`.

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in strict order:
1. **Condition a**: Directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → `@example/payments`
2. **Condition b**: Path starts with `sdk/tests/` → `@example/quality`
3. **Conditions c/d/e**: Any directory component is `generated` (c), `v2` (d), or `models` (e) → `@example/sdk-tooling` (c), `@example/core` (d/e)
4. **Condition f**: Filename ends with `.py` → `@example/core`
Default: `@example/core` unless a specific condition is met

## References
Consult a linked note when applicable to the current path.

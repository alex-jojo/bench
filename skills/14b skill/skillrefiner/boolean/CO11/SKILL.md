---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Evaluate conditions in order and apply the first true condition. Default to @example/quality if none apply.

## Conditions
1. **Payments Module**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), label `@example/payments`.
2. **Generated/v2/Models Directories**: If any directory component is `generated` (c), `v2` (d), or `models` (e), label `@example/core`.
3. **Python Files**: If the filename ends with `.py` (f), label `@example/sdk-tooling`.

## Default
If none of the above conditions are met, label `@example/quality`.

## Key Observations
- `CO11/H06`: Path with `generated` (c) in `sdk/src/payments` was correctly labeled `@example/core`, overriding condition a.
- `CO11/H03`: Path `sdk/tests/payments/v2/...` satisfies condition a and maps to `@example/payments`.
- `CO11/H14`: Path with `generated` and `models` in `sdk/src/payments` was incorrectly labeled `@example/sdk-tooling`, but condition a should take precedence.
- `CO11/H12`: Path starting with `sdk/tests/` and containing `generated`, `v2`, and `models` was labeled `@example/core`.
- `CO11/H02`: Path starting with `sdk/tests/` and containing `v2` was labeled `@example/sdk-tooling` only if it ends with `.py`.

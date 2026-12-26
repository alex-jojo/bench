---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Evaluate the path against these conditions in order. The first matching condition determines the team label.

## Conditions
1. **Generated/Model/V2 with .py**: If any directory component is `generated`, `v2`, or `models` (at any depth) AND the filename ends with `.py` (condition c/d/e AND f), assign `@example/sdk-tooling`.
2. **Test Paths**: If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.
3. **Payments Module**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign `@example/payments`.
4. **Default**: If none of the above apply, assign `@example/core`.

## Key Observations
- `@example/payments` takes precedence over `@example/quality` when both conditions a and b are true (e.g., `sdk/tests/payments/...`).
- `@example/sdk-tooling` overrides `@example/quality` when `generated`, `v2`, or `models` are present with a `.py` file (e.g., CO09/H17).
- `@example/core` is the fallback when no conditions are met (e.g., CO09/H02, where condition a was true but no `.py` file or other conditions were present).
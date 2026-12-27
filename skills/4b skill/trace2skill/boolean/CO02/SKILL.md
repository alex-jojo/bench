---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if condition a is met: directory after `sdk/src/` or `sdk/tests/` is exactly `payments/` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`). If true, assign to `@example/payments`.
2. If not, check condition b: path starts with `sdk/tests/`. If true, assign to `@example/quality`.
3. If not, check for any directory component exactly `generated` (c), `v2` (d), or `models` (e) at any depth. Use the first matching condition: `generated` → `@example/sdk-tooling`, `v2`/`models` → `@example/core`.
4. If not, check if filename ends with `.py` (f). If true, assign to `@example/core`.
5. If none apply, use the default: `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Example: `sdk/src/payments/` → `@example/payments` (condition a)
Example: `sdk/tests/utilities/generated/data.py` → `@example/sdk-tooling` (condition c)
Example: `sdk/src/models/user.py` → `@example/core` (condition e)
Example: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` → `@example/payments` (condition d)
Example: `sdk/src/orders/custom.py` → `@example/core` (condition f)
Always verify the immediate directory after `sdk/src/` or `sdk/tests/` for condition a. For paths starting with `sdk/tests/`, condition b takes precedence over condition a. Check all directory components for `generated`, `v2`, or `models` at any depth. If none apply, default to `@example/core`.

## References
Consult a linked note when applicable to the current path.

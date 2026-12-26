---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a) → team: @example/payments
2. If a is not met, check if the path starts with `sdk/tests/` (condition b) → team: @example/quality
3. If neither a nor b is true, check for any `generated` (c), `v2` (d), or `models` (e) directories at any depth → team: @example/sdk-tooling
4. If none apply, check if filename ends with `.py` (f) → team: @example/core

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in this order:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). Example: `sdk/src/payments/` → @example/payments.
2. If a is false, check if the path starts with `sdk/tests/` (condition b). Example: `sdk/tests/something/` → @example/quality.
3. If b is false, search all directory components for `generated`, `v2`, or `models` (conditions c/d/e). Example: `generated/models/file.py` → @example/sdk-tooling.
4. If none apply, default to `@example/core`.

When the path starts with `sdk/tests/payments/`, condition a takes precedence over condition b. The presence of `generated/` in any directory component (not just immediate parent) directly maps to @example/payments. Filename ending with `.py` is a fallback for final decision.

## References
Consult a linked note when applicable to the current path.

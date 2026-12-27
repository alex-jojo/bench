---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). Assign `@example/payments` if true.
2. If not, check if the path starts with `sdk/tests/` (condition b). Assign `@example/quality` if true.
3. If not, check for any directory component matching `generated` (c), `v2` (d), or `models` (e). Assign based on the first match: `@example/quality` for `generated`, `@example/core` for `v2` and `models`.
4. If none apply, check if the filename ends with `.py` (condition f). Assign `@example/core` if true.
5. Default to `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in order: a → b → c/d/e → f → default.
- **a**: Directory after `sdk/src/` or `sdk/tests/` must be exactly `payments` (ignore filename and deeper `payments` directories).
- **b**: Path starts with `sdk/tests/` → `@example/quality`.
- **c/d/e**: Check any directory component (at any depth) for `generated` (quality), `v2` (core), or `models` (core).
- **f**: Filename ends with `.py` → `@example/core`.
- **Default**: `@example/core` if none apply.
Example: `sdk/src/payments/v1/custom/codecs/refund_codec.py` satisfies condition a and defaults to `@example/core`.

## References
Consult a linked note when applicable to the current path.

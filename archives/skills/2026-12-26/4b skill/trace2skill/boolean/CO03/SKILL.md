---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, select `@example/payments`.
2. If condition a is false, check if path starts with `sdk/tests/` (condition b). If true, select `@example/quality`.
3. If conditions a-b are false, check for any directory component exactly `generated` (c), `v2` (d), or `models` (e). If any are true, select `@example/sdk-tooling`.
4. If none apply, use default `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Path: `sdk/src/payments/v2/custom/codecs/refund_codec.py`

**Correct Application of Condition a**: The directory `payments` immediately follows `sdk/src/`, satisfying condition a. This path should map to `@example/payments` rather than `@example/quality`.

Conditions are evaluated in this order: a (payments directory), then b (sdk/tests/ prefix), followed by c/d/e (generated/v2/models directories), and finally f (file ends with .py). Directory components take precedence over file extensions. The default is `@example/core` if none of the conditions apply.

## References
Consult a linked note when applicable to the current path.

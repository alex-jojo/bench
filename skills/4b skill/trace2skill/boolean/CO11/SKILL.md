---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the path satisfies condition a: directory after `sdk/src/` or `sdk/tests/` is exactly `payments` → team: @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → team: @example/quality
3. If not, check if any directory component is `generated` (c), `v2` (d), or `models` (e) → team: @example/sdk-tooling (for c/d) or @example/payments (for e)
4. If none apply, check if the filename ends with `.py` (condition f) → team: @example/core

## Repository Evidence
Use observations from this repository to guide the choice.

Conditions are evaluated in order: a (payments directory after sdk/src/payments or sdk/tests/payments) first, then b (path starts with sdk/tests/), then c/d/e (any directory component matching generated, v2, or models at any depth). Condition a overrides other conditions. For c/d/e: generated/v2 → @example/sdk-tooling, models → @example/payments. Default to @example/core if none apply.

## References
Consult a linked note when applicable to the current path.

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
- If the directory immediately after `sdk/src/` is `payments`: @example/payments
- Else if any directory component is `generated`, `v2`, or `models`: @example/core
- Else if the path starts with `sdk/tests/`: @example/quality
- Else: @example/core

## Key Observations
- CO11/H06: `generated` overrides `payments` module (a) → @example/core
- CO11/H08: `payments` directory after `sdk/tests/` overrides `sdk/tests/` (b) → @example/payments
- CO11/H09: `v2` and `models` (c/d/e) override `payments` and `sdk/tests/` → @example/core
- CO11/H17: `v2` (d) overrides `payments` and `sdk/tests/` → @example/core
- CO11/H03: `sdk/tests/payments/` → @example/payments (a)
- CO11/H05: `sdk/tests/` → @example/quality (b)


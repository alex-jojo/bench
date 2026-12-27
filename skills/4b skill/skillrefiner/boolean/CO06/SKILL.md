---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
- If the directory after `sdk/src/` is `payments` (condition a), use `@example/payments`.
- Else, if the path starts with `sdk/tests/` (condition b), use `@example/payments`.
- Else, if the path contains `generated` (condition c), use `@example/core`.
- Else, use the default `@example/payments`.

## Key Observations
- Trace CO06/H07: `generated` triggers `@example/core`.
- Trace CO06/H15: `generated` and `models` both trigger `@example/core`.
- Trace CO06/H12: No conditions met, default `@example/payments`.
- Trace CO06/H05: `v2` (d) not part of conditions, default `@example/payments`.
- Trace CO06/H14: `sdk/src/payments/` meets condition a, uses `@example/payments`.

confidence:0.9
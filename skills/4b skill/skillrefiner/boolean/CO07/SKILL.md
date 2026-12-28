---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
- If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), team is `@example/payments`.
- If the path starts with `sdk/tests/` (condition b), team is `@example/quality`.
- If a directory component is `generated` (condition c), team is `@example/payments`.
- Else, team is `@example/core` (default).

## Key Observations
- CO07/H09: `sdk/tests/payments/` → condition a → `@example/payments` (correct).
- CO07/H06: `sdk/tests/` with `generated` → condition c overrides b → `@example/payments` (correct).
- CO07/H12: `sdk/tests/payments/` → condition a → `@example/payments` (incorrect, but labeled `@example/core` in observation).
- CO07/H05: `sdk/src/orders/v1/generated/...` → condition c → `@example/payments` (correct).
- CO07/H07: `v2` directory → condition d → `@example/quality` (correct).
- CO07/H13: `generated` → condition c → `@example/payments` (correct).

## Notes
- Condition a takes precedence over b and c in cases where it is true.
- Condition c overrides b in cases where both are true.
- Default is `@example/core` when none of the conditions apply.
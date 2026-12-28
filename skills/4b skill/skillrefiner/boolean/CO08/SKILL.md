---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
- If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, team is `@example/payments`.
- If the path starts with `sdk/tests/`, and no other conditions apply, team is `@example/core`.
- If `generated` is a directory component, team is `@example/sdk-tooling`.
- If `v2` is a directory component, team is `@example/payments`.
- If `models` is a directory component, team is `@example/core`.
- If the filename ends with `.py`, team is `@example/quality`.
- Default is `@example/core` when none of the above apply.

## Key Observations
- CO08/H09: `sdk/src/payments/...` triggers condition a, team is `@example/payments`.
- CO08/H19: `sdk/tests/payments/...` triggers condition a, team is `@example/payments`.
- CO08/H20: `generated` and `payments` both present, but team is `@example/quality` (conflict).
- CO08/H05: `generated` triggers condition c, team is `@example/sdk-tooling`.
- CO08/H06: `.py` file triggers condition f, team is `@example/quality`.
- CO08/H02: `models` triggers condition e, team is `@example/sdk-tooling` (conflict).


---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
- If the path starts with `sdk/tests/` (condition b), submit `@example/sdk-tooling`.
- If the path contains `models` (condition e), submit `@example/core`.
- If the path contains `v2` (condition d), submit `@example/quality`.
- If the path contains `generated` (condition c), submit `@example/sdk-tooling`.
- If the path has `payments` after `sdk/src/` (condition a), submit `@example/payments`.
- Otherwise, submit `@example/core` (default).

## Key Observations
- `CO03/H02`: `v2` (d) overrides `payments` (a) → `@example/quality`.
- `CO03/H17`: `models` (e) overrides `tests/` (b) → `@example/core`.
- `CO03/H09`: `payments` (a) is prioritized over `generated` (c) → `@example/payments`.
- `CO03/H10`: `models` (e) overrides `tests/` (b) and `payments` (a) → `@example/core`.
- `CO03/H16`: `generated` (c) is prioritized over `payments` (a) → `@example/payments`.


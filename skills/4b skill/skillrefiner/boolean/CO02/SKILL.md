---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
- If the path starts with `sdk/tests/` and contains `v2` or `generated/models` directories, override condition b to `@example/payments` despite b being true.
- If the path starts with `sdk/tests/`, the team is `@example/quality` unless overridden by `v2` or `generated/models`.
- If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments`.
- If the directory contains `generated`, the team is `@example/sdk-tooling`.
- If the directory contains `v2`, the team is `@example/payments`.
- If the directory contains `models`, the team is `@example/core`.
- Default: `@example/core`.

## Key Observations
- CO02/H14: `sdk/tests/payments/...` triggers condition b (sdk/tests) and a (payments), but condition b overrides a, leading to `@example/quality`.
- CO02/H03: `sdk/tests/...` with `generated/models` overrides b, leading to `@example/payments`.
- CO02/H05: `v2` directory triggers `@example/payments` despite other conditions.
- CO02/H19: `models` directory triggers `@example/core` despite other conditions.
- CO02/H17: `sdk/src/payments/...` triggers a, but `v2` and `models` override, leading to `@example/core`.

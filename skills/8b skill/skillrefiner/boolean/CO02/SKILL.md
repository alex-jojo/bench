---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
1. **Condition b (path starts with `sdk/tests/`)** → `@example/quality` (highest priority)
2. **Condition a (directory after `sdk/src/` is `payments`)** → `@example/payments`
3. **Condition d (directory component is `v2`)** → `@example/payments` (overrides condition a if both are true)
4. **Condition c (directory component is `generated`)** → `@example/sdk-tooling`
5. **Condition e (directory component is `models`)** → `@example/sdk-tooling`
6. **Condition f (filename ends with `.py`)** → default `@example/core` (only if no other conditions are met)

Default: `@example/core`


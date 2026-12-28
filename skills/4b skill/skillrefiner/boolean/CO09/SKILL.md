---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
- If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.
- Else if the path starts with `sdk/tests/`, the team is `@example/core`.
- Else if a directory component is exactly `generated`, the team is `@example/sdk-tooling`.
- Else, the team is `@example/core`.

## References
Consult a linked note when applicable to the current path.

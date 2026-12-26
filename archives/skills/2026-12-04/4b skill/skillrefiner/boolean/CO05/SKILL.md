name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

### Conditions
1. If the path starts with `sdk/tests/payments/`, assign `@example/payments`.
2. If the path starts with `sdk/tests/`, check for `generated` (c) first. If found, assign `@example/sdk-tooling`. If not, check for `v2` (d) or `models` (e). If found, assign `@example/sdk-tooling`.
3. If any of the directories `generated`, `v2`, or `models` exist in the path, assign `@example/core`.
4. Otherwise, assign `@example/core` as default.
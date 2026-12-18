---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

## Rules
1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, map to `@example/payments`. This takes precedence over all other conditions.
2. **Condition (c OR d OR e)**: If any of the directories `generated`, `v2`, or `models` exist at any depth in the path, map to `@example/sdk-tooling`. This overrides `@example/quality` for paths with `generated` directories.
3. **Condition b**: If the path starts with `sdk/tests/`, map to `@example/quality`. This is evaluated after conditions a and (c/d/e).
4. **Condition f**: If the filename ends with `.py`, map to `@example/core`. This is evaluated after conditions a, (c/d/e), and b.
5. **Default**: If none of the above conditions apply, map to `@example/core`.


---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
1. **Condition b (path starts with `sdk/tests/`)**: If true, map to `@example/quality`. This takes precedence over other conditions due to evaluation order.
2. **Condition c (any directory component is `generated`)**: If true, map to `@example/sdk-tooling`. This overrides condition a but is secondary to condition b.
3. **Condition a (directory after `sdk/src/` or `sdk/tests/` is `payments`)**: If true, map to `@example/payments`. This overrides condition c but is secondary to condition b.
4. **Default**: If none of the above conditions are met, map to `@example/core`.

## References
Consult a linked note when applicable to the current path.


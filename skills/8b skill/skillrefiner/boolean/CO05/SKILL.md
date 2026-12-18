---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
1. **Condition 1**: If the path contains `v2` (d), `models` (e), **and** ends with `.py` (f), map to `@example/sdk-tooling`.
2. **Condition 2**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (a), map to `@example/payments`.
3. **Condition 3**: If the path starts with `sdk/tests/` (b), map to `@example/quality`.
4. **Default**: If none of the above conditions are met, use `@example/core`.

## References
Consult a linked note when applicable to the current path.

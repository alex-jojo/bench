---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the path satisfies condition a (directory after sdk/src/ or sdk/tests/ is exactly payments)
2. If not, check condition b (path starts with sdk/tests/)
3. Verify directory structure for exact matches to generated, v2, or models at any depth
4. Use filename ending with .py as final check if needed

## Repository Evidence
Use observations from this repository to guide the choice.

1. For paths starting with `sdk/tests/payments/`, condition a (payments module) takes precedence over condition b (tests directory)
2. Always verify the directory immediately after `sdk/tests/` is exactly `payments` for condition a
3. Inspect all directory components for `generated`, `v2`, or `models` at any depth (e.g., `sdk/src/orders/v1/generated/models/` satisfies c and e)
4. Evaluate conditions in order: a (payments dir after sdk/src/tests/), then b (path starts with sdk/tests/), then c/d/e (directory keywords)
5. Use default team only if none of the conditions apply

## References
Consult a linked note when applicable to the current path.

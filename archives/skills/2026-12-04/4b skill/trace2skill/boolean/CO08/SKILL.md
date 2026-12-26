---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if path satisfies condition a (directory after `sdk/src/` or `sdk/tests/` is exactly `payments`)
2. If not, check condition b (path starts with `sdk/tests/`)
3. If not, check if any of c/d/e (directories `generated`, `v2`, or `models`) exist at any depth
4. If not, check if filename ends with `.py` (condition f)
5. Assign team based on first true condition: a → @example/payments, b → @example/quality, c/d/e → @example/sdk-tooling, f → @example/core

## Repository Evidence
Use observations from this repository to guide the choice.

Always evaluate conditions in strict order: a → b → c/d/e → f. Check all directory components at any depth for c, d, e. When paths start with `sdk/tests/`, prioritize condition a (directory after `sdk/tests/` is `payments`). Verify directory structure carefully to avoid misapplication of conditions. Explicitly map conditions to teams: a → @example/payments, b → @example/quality, c/d/e → @example/sdk-tooling, f → @example/core. Example: `generated/models/file.py` satisfies both c and e, mapping to @example/sdk-tooling.

## References
Consult a linked note when applicable to the current path.

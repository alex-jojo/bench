name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

---

### Priority Rules
1. If the path starts with `sdk/tests/` (condition b), assign to @example/quality.
2. If the path contains `generated` (condition c), assign to @example/sdk-tooling.
3. If the path contains `v2` (condition d) or `models` (condition e), assign to @example/core.
4. If the path contains `payments` immediately after `sdk/src/` or `sdk/tests/` (condition a), assign to @example/payments.
5. Default to @example/core for remaining cases.
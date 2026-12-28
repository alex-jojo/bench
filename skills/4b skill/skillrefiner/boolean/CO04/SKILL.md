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
1. If the path contains a directory named `payments` immediately after `sdk/src/` or `sdk/tests/`, assign `@example/payments`.
2. Else, if any of the directories `generated`, `v2`, or `models` exist at any depth, assign `@example/sdk-tooling`.
3. Else, if the path starts with `sdk/tests/`, assign `@example/quality`.
4. Default to `@example/core` if none of the above apply.


## Key Observations
- Trace CO04/H16: Path `sdk/tests/payments/...` satisfies condition 1 (payments directory after tests) and overrides condition 3 (tests prefix).
- Trace CO04/H19: Path `sdk/tests/generated/payments/...` satisfies condition 2 (generated directory) and assigns `@example/sdk-tooling`.
- Trace CO04/H05: Path `sdk/tests/payments/...` satisfies condition 1 and overrides condition 3.
- Trace CO04/H02: No conditions apply, default to `@example/core`.
- Trace CO04/H14: Path `sdk/tests/payments/...` satisfies condition 1 and overrides condition 3.


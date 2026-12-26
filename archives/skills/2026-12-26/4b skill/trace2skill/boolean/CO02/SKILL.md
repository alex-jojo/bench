---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the path meets condition a: the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If not, search all directory components for `generated` (c), `v2` (d), or `models` (e). If any are found, assign `@example/sdk-tooling`.
4. If not, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
5. Default: `@example/core` if none apply.

## Repository Evidence
Use observations from this repository to guide the choice.

Conditions must be evaluated in strict order:
- **a**: Payments directory after `sdk/src/` or `sdk/tests/` → `@example/payments`
- **b**: Path starts with `sdk/tests/` → `@example/quality`
- **c/d/e**: Any `generated`, `v2`, or `models` directory component → `@example/sdk-tooling`
- **Specific case**: If path starts with `sdk/tests/` and next directory is `payments`, **always apply condition a first**.
- Validate directory hierarchy for conditions c, d, e at all depths.
- **f**: Filename ends with `.py` → `@example/core`
- Default: `@example/core` if none apply.

## References
Consult a linked note when applicable to the current path.

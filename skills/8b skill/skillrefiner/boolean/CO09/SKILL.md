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
1. **Condition a (payments directory)**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`. This takes precedence over other conditions.
2. **Condition b (sdk/tests prefix)**: If the path starts with `sdk/tests/`, the team is `@example/quality`, unless condition a is also true (see below).
3. **Condition c/d/e (generated/v2/models directories)**: If any directory component is `generated`, `v2`, or `models` (at any depth), the team is `@example/sdk-tooling`. This applies only if conditions a and b are false.
4. **Default**: If none of the above conditions are met, the team is `@example/core`.


## Key Observations
- **CO09/H03**: `sdk/tests/` (condition b) → `@example/quality` (correct). Condition a is false.
- **CO09/H08**: `sdk/tests/payments/` (condition a) → `@example/payments` (correct). Condition b is also true but overridden by condition a.
- **CO09/H02**: `sdk/tests/payments/` (conditions a and b both true) → `@example/core` (correct). This indicates a special case where both a and b are true, and the default applies.
- **CO09/H15**: `models` (condition e) → `@example/sdk-tooling` (correct). Conditions a and b are false.
- **CO09/H18**: `sdk/tests/payments/v2/...` (condition a) → `@example/payments` (correct). Condition b is true but overridden by a.


## Conflicts and Resolutions
- **CO09/H02** contradicts the initial assumption that condition a overrides b. This observation indicates that when both a and b are true, the default team `@example/core` is applied. This is an exception to the general rule.


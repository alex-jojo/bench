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

---

## Conditions
1. **Condition a**: The directory immediately after `sdk/src/` is `payments`. If true, team is `@example/payments`.
2. **Condition b**: The path starts with `sdk/tests/`. If true, team is `@example/quality`.
3. **Condition c**: A directory component is exactly `generated`. If true, team is `@example/sdk-tooling`.
4. **Default**: If none of the above, team is `@example/core`.

## Key Observations
- **CO01/H01**: `sdk/src/payments/` → Condition a applies, team is `@example/payments`.
- **CO01/H13**: `sdk/tests/orders/v1/generated/models/...` → Condition b (path starts with tests) is true, but `generated` is also present. However, condition b takes precedence over c, so team is `@example/quality` (correct team is `@example/sdk-tooling`, suggesting exception for 'generated' in tests paths).
- **CO01/H10**: `sdk/src/orders/v1/generated/...` → Condition c is true (generated), but 'payments' is not in path. Default is `@example/core`.
- **CO01/H05**: `sdk/tests/orders/v1/custom/models/...` → Condition e (models) overrides other conditions, team is `@example/core`.

## Conflicts Resolved
- Condition c (generated) is only valid if 'payments' is not in the path. If 'generated' is present but 'payments' is in the path, default applies.
- Condition a (payments after sdk/src) takes precedence over all others, including condition b (tests paths).

---

## Example
For a path like `sdk/src/payments/`, condition a is true → team is `@example/payments`.
For a path like `sdk/tests/orders/v1/generated/models/...`, condition b is true → team is `@example/quality` (but correct team is `@example/sdk-tooling`, indicating possible exception for 'generated' in tests paths).

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, map to `@example/payments`. This takes precedence over all other conditions.
2. **Condition b**: If the path starts with `sdk/tests/` and contains `generated` as a directory component, map to `@example/quality`. Otherwise, proceed to check other conditions.
3. **Condition c**: If the path contains `generated` as a directory component (at any depth), map to `@example/quality`.
4. **Condition d**: If the path contains `v2` as a directory component, map to `@example/core`.
5. **Condition e**: If the path contains `models` as a directory component, map to `@example/payments`.
6. **Default**: If none of the above conditions are met, map to `@example/core`.

## Key Observations
- **CO08/H09**: `sdk/src/payments/v2/generated/refund_codec.py` satisfies condition a, confirming `@example/payments` is correct despite `generated` and `v2`.
- **CO08/H11**: `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies condition b and c, but the correct team is `@example/payments`, indicating condition a overrides condition b when applicable.
- **CO08/H15**: `sdk/tests/` triggers condition b, but no other conditions apply, defaulting to `@example/core`.
- **CO08/H17**: `sdk/tests/payments/v2/custom/models/test_refund.py` satisfies condition a, overriding condition b and d.

## Example
For `sdk/tests/payments/v2/custom/models/test_refund.py`: Condition a is true → `@example/payments`.
For `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`: Condition b and c are true → `@example/quality`.
For `sdk/src/orders/v1/generated/models/dispatch.ts`: Condition e is true → `@example/payments`.

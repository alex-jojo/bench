---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Conditions and Labels
### Ordered Evaluation
1. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → **@example/payments**
   - Example: `sdk/tests/payments/v2/models/test_refund.py` → `payments` is the immediate directory after `sdk/tests/`.
   - Overrides all other conditions.

2. **Condition c/d/e**: Any directory component in the path is `generated`, `v2`, or `models` → **@example/sdk-tooling**
   - Example: `sdk/src/orders/v2/generated/models/dispatch.ts` → contains `v2` and `generated`.
   - Takes precedence over condition b.

3. **Condition b**: Path starts with `sdk/tests/` → **@example/quality**
   - Example: `sdk/tests/orders/v1/custom/models/dispatch.test.ts` → starts with `sdk/tests/` but lacks `payments`.

4. **Default**: None of the above → **@example/core**

## Key Observations
- **Trace CO04/H05, H06, H09, H10, H13, H15, H20**: Confirmed `payments` as the immediate directory after `sdk/src/` or `sdk/tests/` takes precedence over deeper `generated`, `v2`, or `models`.
- **Trace CO04/H08**: Path with `sdk/tests/` and `generated`/`models` was incorrectly labeled `@example/sdk-tooling`, ruling out `@example/quality`.
- **Trace CO04/H17, H19**: Paths with `generated`/`v2`/`models` map to `@example/sdk-tooling` regardless of `sdk/tests/` prefix.
- **Trace CO04/H03, H14**: `payments` as the immediate directory after `sdk/tests/` overrides `generated`/`v2`/`models`.

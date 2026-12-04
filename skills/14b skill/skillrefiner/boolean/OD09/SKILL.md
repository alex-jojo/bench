---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order based on strict condition evaluation order.

## Checkout Procedure
Evaluate conditions in this strict sequence: a → b → c → d → e → f. Apply the first true condition's mapped promotion immediately and stop evaluation. If no conditions are true, apply the default.

## Store Evidence
- If merchandise subtotal ≥ CNY 200 (d) is true at any point in evaluation, apply "Double points" immediately.
- If membership status is "Member" (b) is true at any point, apply "Double points" immediately.
- If (b AND a) is true, apply "Double points" without further evaluation.
- If (b AND c) is true, apply "CNY 20 off".
- If (b AND (e OR f)) is true, apply "CNY 20 off".
- If d is true and no prior conditions applied, apply "Double points".
- Default to "No promotion" if all conditions fail.

## References
Consult linked notes only if explicitly stated in condition mappings.
---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in sequence: (c AND d) → (f AND e) → (b AND a). Apply the first true condition's promotion.
2. Double-check order facts (a-f) and ensure each is used exactly once.
3. Default to "No promotion" only if all conditions are false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: a → b → c → d → e → f. Use all six facts exactly once across conditions.
2. Condition mappings:
   - (c AND d) → "CNY 20 off"
   - (f AND e) → "Free shipping"
   - (b AND a) → "Double points"
3. Default: "No promotion" if all conditions fail.
4. Verify order facts (e.g., order_channel, order_day) before submission.

## References
Consult a linked note when its description applies to the order.

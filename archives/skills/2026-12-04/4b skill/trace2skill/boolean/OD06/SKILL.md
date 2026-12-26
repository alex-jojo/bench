---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check if (c AND d) is true → 'CNY 20 off'.
2. If false, check if (e OR f) is true → 'Free shipping'.
3. If false, check if (a AND b) is true → 'Double points'.
4. Default: 'No promotion' if all conditions are false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict sequence: (c AND d) → 'CNY 20 off', then (e OR f) → 'Free shipping', then (a AND b) → 'Double points'.
2. Verify each fact (a-f) is used exactly once across conditions.
3. Prioritize store-brand item (e) for 'Free shipping' when applicable.

## References
Consult a linked note when its description applies to the order.

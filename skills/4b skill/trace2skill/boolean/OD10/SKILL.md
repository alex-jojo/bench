---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Verify each fact's validity before applying conditions. Check order_channel and subtotal specifically to avoid misreadings.
2. Always verify numeric thresholds (e.g., merchandise subtotal ≥ 200 CNY) before applying promotions. Do not assume values meet thresholds unless explicitly confirmed in the order data.
3. Evaluate conditions in strict order: (a and c) → (d and e) → (f). Confirm all facts are accurately interpreted before applying conditions.
4. If the customer is a member (b) and this is their first order (a), apply "Double points".
5. If the order was placed on Saturday/Sunday (f) and includes a store-brand item (e), apply "Free shipping".
6. If the order is placed through the app (c) and subtotal ≥ 200 CNY (d), apply "CNY 20 off".
Default: "No promotion"

## References
Consult a linked note when its description applies to the order.

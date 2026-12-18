---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- If d (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) is true, select "CNY 20 off".
- Else if e (product_brands includes store-brand item) is true, select "Free shipping".
- Else if f (order_day is Saturday) is true, select "Free shipping".
- Else, select "No promotion".

## References
Consult a linked note when its description applies to the order.

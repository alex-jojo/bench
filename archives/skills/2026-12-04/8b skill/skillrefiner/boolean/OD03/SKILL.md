name: checkout-promotion
description: Choose the promotion applied by a store to the current order.

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.


### Condition Evaluation Rules
1. **First-time order (a)**: Apply 'Double points' promotion.
2. **Weekend order (f)**: Apply 'Free shipping' promotion.
3. **App order (c) with subtotal ≥ CNY 200 (d) or store-brand item (e)**: Apply 'CNY 20 off' promotion.
4. **Default**: 'No promotion' if none of the above conditions are met.

### Priority Order
Conditions are evaluated in strict sequence: a → f → (c AND (d OR e)). The first true condition determines the promotion. Subsequent conditions are ignored even if true.
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.


### Conditions:
1. If (d AND e) → "CNY 20 off"
2. Else if (f AND c) → "Free shipping"
3. Else if (b AND a) → "Double points"
4. Else → "No promotion"

### Guardrails:
- If e (store-brand item) is true, exclude "Double points"
- If f (weekend) is true, exclude "Double points"
- If c (app order) is true, exclude "Double points"
- Conditions must be evaluated in strict sequential order
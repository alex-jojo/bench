# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in order: a → b → c → d → e → f. 2. Apply first true condition's promotion. 3. Use 'No promotion' only if all conditions are false. 4. Always return exact promotion text. 5. Confirm subtotal (d) is ≥ 200 CNY. 6. Validate store-brand (e) and weekend (f) presence.

## Store Evidence
Use the observations recorded for this store to guide the choice.

Evaluate conditions in strict order: a (first order) → b (membership) → c (app) → d (subtotal ≥ CNY 200) → e (store-brand item) → f (weekend). Apply first true condition. Default is 'No promotion' only when all conditions are false. Ensure each fact (a-f) is used exactly once across conditions. Verify exact subtotal for d (200 CNY) and validate presence of e (store-brand) and f (weekend).

## References
Consult a linked note when its description applies to the order.


## References

[Condition Order and Fact Usage](references/condition-order.md)

## File references/condition-order.md

## Condition Order and Fact Usage

Use the following steps to evaluate conditions:
1. Check condition a (first order) first
2. Then check b (membership), c (app), d (subtotal), e (store-brand), f (weekend) in sequence
3. Each condition must use exactly one or more of the six facts without overlap
4. Apply the first true condition, defaulting to 'No promotion' if none apply


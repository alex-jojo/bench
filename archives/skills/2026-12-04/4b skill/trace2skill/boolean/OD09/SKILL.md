# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Confirm all six facts (a, b, c, d, e, f)
2. Check a (first order) → Double points
3. If false, check (b and d) → CNY 20 off
4. If false, check (c or e or f) → Free shipping
5. If all false, use default: No promotion

Condition Mapping Guide for detailed promotion logic## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: a → (b and d) → (c or e or f). Use first true condition.
2. Verify all six facts: a (first order), b (membership), c (app), d (subtotal ≥ CNY 200), e (store-brand), f (weekend).
3. For (b and d): check both facts explicitly.
4. For (c or e or f): check any one of the three.
5. Map facts to promotions: a → Double points; b and d → CNY 20 off; c/e/f → Free shipping.

Condition Mapping Guide## References
Consult a linked note when its description applies to the order.

Condition Mapping Guide for detailed promotion logic


## File references

## Condition Mapping Guide

- a: First order → Double points
- b and d: Member + subtotal ≥ CNY 200 → CNY 20 off
- c or e or f: App order, store-brand item, or weekend → Free shipping


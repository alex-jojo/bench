---
name: gift-packing-based-on-order-attributes
description: |
  A high-level skill that guides the packing and sealing of gifts based on customer order attributes.
---

## Purpose
Provides a general framework for determining which items to pack and when to seal a gift box based on customer order attributes.

## When to Use
When a gift needs to be packed and sealed according to the customer's order attributes (first_order, birthday, courier, gift_wrap, member).

## Inputs / Expected Context
- Order attributes: first_order, birthday, courier, gift_wrap, member
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. **Evaluate Order Attributes**: Check the values of first_order, birthday, courier, gift_wrap, and member.
2. **Pack Items Based on Conditions**: 
   - Pack item a (Tea) if first_order is true.
   - Pack item b (Cookies) if first_order is true.
   - Pack item c (Birthday card) if birthday is true.
   - Pack item d (Tasting sample) if courier is true.
   - Pack item e (Decorative ribbon) if gift_wrap is true.
   - Pack item f (Extra cushioning pad) if courier is true.
   - Pack item x (Brand sticker) if member is true.
   - Pack item y (Coaster) if gift_wrap is true.
3. **Seal the Box**: Only seal the box when it contains exactly one unit of each required item and no others.

## Verification
- Confirm that the box contains exactly one unit of each item required by the order attributes.
- Ensure no extra items are included in the box.

## Constraints / Guardrails
- The box must contain exactly one unit of each required item and no others.
- No item can be removed once packed.
- The sealing process must be completed only after verifying the box meets the criteria.

## Output
A sealed gift box containing exactly one unit of each required item based on the customer's order attributes.

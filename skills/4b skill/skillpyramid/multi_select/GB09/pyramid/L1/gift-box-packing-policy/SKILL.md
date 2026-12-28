---
name: gift-box-packing-policy
description: |
  High-level policy for determining required items in a gift box based on order attributes
---

# Gift Box Packing Policy Based on Order Attributes

## Purpose
A reusable framework for determining which items to pack in a gift box based on order attributes like birthday, gift wrapping, delivery method, and customer status.

## When to Use
- When a gift box needs to be packed according to order attributes
- When multiple items are required based on specific conditions
- When the box must be sealed only after meeting exact packing criteria

## Inputs / Expected Context
- Order attributes: birthday (boolean), gift_wrap (boolean), courier (boolean), first_order (boolean), member (boolean)
- Available shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Check each item's required condition based on order attributes:
   - Pack a (Tea) if birthday is true or first_order is true
   - Pack b (Cookies) if birthday is true or gift_wrap is true
   - Pack c (Birthday card) if gift_wrap is true
   - Pack d (Tasting sample) if gift_wrap is false
   - Pack e (Decorative ribbon) if gift_wrap is true
   - Pack f (Extra cushioning pad) if courier is true
   - Pack x (Brand sticker) if member is false
   - Pack y (Coaster) if gift_wrap is true

2. Pack each required item exactly once
3. Seal the box only when it contains exactly one unit of each required item and no others

## Verification
- Confirm the box contains exactly the required items
- Ensure no extra items are packed
- Verify the box is sealed only after meeting the exact packing criteria

## Constraints / Guardrails
- Items are only packed if their required condition is met
- No item can be removed once packed
- Sealing is restricted to the exact packing state
- Extra items or multiple copies of required items result in failed sealing

## Output
A sealed gift box containing exactly one unit of each required item based on the order attributes, with no extra items

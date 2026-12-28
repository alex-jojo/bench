---
name: gift-packing-based-on-order-attributes
description: |
  Abstract skill that determines gift packing requirements based on order attributes (birthday, member, first_order, gift_wrap, courier)
---

# Gift Packing Based on Order Attributes

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## When to Use
- When the order includes attributes that influence packing decisions (birthday, member, first_order, gift_wrap, courier)
- When the policy requires items to be packed based on attribute conditions
- When multiple lower-level skills share the same logical framework for attribute-based packing

## Inputs / Expected Context
- Order attributes: birthday (boolean), member (boolean), first_order (boolean), gift_wrap (boolean), courier (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Evaluate each order attribute to determine required items:
   - If `birthday` is true, pack `c` (Birthday card)
   - If `courier` is true, pack `f` (Extra cushioning pad)
   - If `gift_wrap` is true, pack `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad), `e` (Decorative ribbon)
   - If `member` is true, pack `x` (Brand sticker)
   - If `first_order` is true, pack `a` (Tea), `b` (Cookies), `d` (Tasting sample), `y` (Coaster)
2. Combine all required items from the above conditions
3. Seal the box only when it contains exactly one unit of each required item and no others

## Verification
- The box must contain exactly the items determined by the attribute conditions
- No extra items should be packed
- No missing items should be omitted based on the attributes

## Constraints / Guardrails
- The policy is fixed and does not change based on external factors
- Items are only packed if explicitly required by the attributes
- The sealed box must contain exactly the required items, no more, no less
- The order attributes are the sole determinants of packing requirements

## Output
A sealed box containing exactly the items required by the order attributes, with no extra or missing items

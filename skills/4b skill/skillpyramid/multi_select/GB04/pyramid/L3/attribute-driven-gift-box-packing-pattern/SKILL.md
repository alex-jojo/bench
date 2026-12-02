---
name: attribute-driven-gift-box-packing-pattern
description: |
  High-level pattern for attribute-based gift box composition
---

# Attribute-Driven Gift Box Packing Pattern

## Purpose
A high-level guide for composing gift boxes based on customer order attributes, abstracting common procedural logic across multiple profiles.

## When to Use
When packing a gift box for an order with defined attributes (birthday, first_order, member, gift_wrap, courier) that determine item inclusion.

## Inputs / Expected Context
- Order attributes: birthday (boolean), first_order (boolean), member (boolean), gift_wrap (boolean), courier (boolean)
- Shelf inventory: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Evaluate order attributes to determine required items:
   - Check if "birthday" is true → include c (Birthday card)
   - Check if "first_order" is true → include a (Tea), b (Cookies), y (Coaster)
   - Check if "courier" is true → include d (Tasting sample), f (Extra cushioning pad)
   - Check if "gift_wrap" is true → include e (Decorative ribbon)
   - Check if "member" is true → include x (Brand sticker)
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Verification
- Box contains exactly one unit of each required item
- No extra items are packed
- No missing required items

## Constraints / Guardrails
- Items are required based on up to two attributes
- Exactly one unit of each required item must be present
- No item can be removed after packing
- Sealing is only allowed when the box meets the exact requirements

## Output
A sealed gift box containing exactly one unit of each item required by the order attributes, with no extra or missing items.

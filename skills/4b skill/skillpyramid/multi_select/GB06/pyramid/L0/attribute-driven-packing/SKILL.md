---
name: attribute-driven-packing
description: |
  Packs items based on order attributes (first_order, courier, gift_wrap, birthday, member) when their conditions are met
---

# Attribute-Driven Packing

## Purpose
Packs items according to specific order attributes when their conditions are met.

## When to Use
- When `first_order` is true
- When `courier` is true
- When `gift_wrap` is true
- When `birthday` is true
- When `member` is true

## Inputs / Expected Context
- `first_order` (boolean)
- `courier` (boolean)
- `gift_wrap` (boolean)
- `birthday` (boolean)
- `member` (boolean)

## Workflow
1. If `first_order` is true, pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample)
2. If `courier` is true, pack `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster)
3. If `gift_wrap` is true, pack `e` (Decorative ribbon), `y` (Coaster), and `f` (Extra cushioning pad)
4. If `birthday` is true, pack `c` (Birthday card)
5. If `member` is true, pack `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad), and `x` (Brand sticker)
6. Ensure exactly one unit of each required item and no extras

## Verification
- Box contains exactly one unit of each required item
- No extra items are packed
- All required items are included when their conditions are met

## Constraints / Guardrails
- Items are only packed when their respective conditions are true
- No items are removed once packed
- Packing order is unrestricted
- Sealing is only allowed when the box contains exactly the required items

## Output
Expected result: A sealed box containing exactly one unit of each required item based on the order attributes

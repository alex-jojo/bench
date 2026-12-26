---
name: multi-select-gb12-r20
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Purpose
Packs gift items based on order attributes while reusing shared conditional inclusion logic.

## When to Use
- When packing a gift box with `gift_wrap`, `member`, `first_order`, or `birthday` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: attributes are defined | provides: core item inclusion rules]
2. **If `gift_wrap` is true**: Include **f (Extra cushioning pad)** and **y (Coaster)** as supplementary items.
3. **If `member` is true**: Include **x (Brand sticker)** as an optional member benefit.
4. Seal when box contains exactly required items (no extras, no omissions).

## Verification
- Confirm the box contains core items from shared logic plus supplementary items based on `gift_wrap` and `member` attributes.

## Constraints / Guardrails
- Only use the shared skill for core item inclusion.
- Supplementary items (f, x, y) are optional and must be explicitly conditionally included.
- Avoid overpacking by strictly following attribute-based inclusion rules.

## Output
- A gift box containing required items from shared logic plus supplementary items based on `gift_wrap` and `member` attributes.

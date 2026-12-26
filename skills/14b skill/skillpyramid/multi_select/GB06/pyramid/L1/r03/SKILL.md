---
name: multi-select-gb06-r03
description: |
  Provisional Skill for Gift Box Packing with Conditional First-Order Reuse
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift boxes with specific items based on order attributes, reusing a lower-level skill for first-time customer orders.

## When to Use
When handling gift box packing for orders with specific attribute combinations, particularly when `first_order` is true.

## Inputs / Expected Context
- Order slip with attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker), f (Extra cushioning pad), y (Coaster)

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]
2. If `birthday` is true, `member` is true, `first_order` is true, `gift_wrap` is false, and `courier` is true:
   - Pack **e (Decorative ribbon)** using pack("e")
3. **Do not pack x (Brand sticker)** under these conditions.
4. Seal the box only when exactly one unit of each of a, b, d, and e is present, with no other items.

## Verification
Confirm the box contains exactly one unit each of a (Tea), b (Cookies), d (Tasting sample), and e (Decorative ribbon) when the required conditions are met. Ensure x is excluded.

## Constraints / Guardrails
- Only applicable when `first_order` is explicitly confirmed for the reuse reference
- Does not consider other attributes like `birthday`, `gift_wrap`, or `courier` for the reused skill
- Requires explicit validation of e's inclusion based on combined conditions

## Output
A gift box containing exactly one unit each of items a (Tea), b (Cookies), d (Tasting sample), and e (Decorative ribbon) when conditions are met, with x excluded.

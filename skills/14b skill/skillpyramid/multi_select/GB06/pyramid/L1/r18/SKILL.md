---
name: multi-select-gb06-r18
description: |
  Provisional Skill for Gift Box Packing with Reused First-Order Logic
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift boxes according to order attributes while reusing conditional logic for first-time customer items.

## When to Use
When processing gift box packing tasks with explicit order attributes (birthday, member, first_order, gift_wrap, courier).

## Inputs / Expected Context
- Order slip with attributes: birthday, member, first_order, gift_wrap, courier
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)
- Access to pack() and seal() tools

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]
2. If `birthday: true`, pack item c (Birthday card)
3. If `gift_wrap: true`, pack item e (Decorative ribbon)
4. If `member: true`, pack item x (Brand sticker)
5. If `courier: true`, consider packing item f (Extra cushioning pad) - unconfirmed requirement
6. Seal the box only when it contains exactly one unit of required items (based on order attributes)

## Verification
Confirm the box contains:
- a (Tea), b (Cookies), and d (Tasting sample) when first_order: true (via reused skill)
- c (Birthday card) when birthday: true
- e (Decorative ribbon) when gift_wrap: true
- x (Brand sticker) when member: true
- No items included unless explicitly required by order attributes

## Constraints / Guardrails
- Only applies to gift box packing tasks
- Does not handle untested items y (Coaster) or uncertain item f (cushioning pad)
- Reused skill only handles first_order: true condition
- Must verify all item inclusions match current order attributes

## Output
A gift box containing exactly one unit of each item required by the order attributes, sealed with no extraneous items.

---
name: multi-select-gb06-r07
description: |
  Gift-Packing Skill for Profile-27 with conditional first-order item inclusion
---

# Gift-Packing Skill for Profile-27

## Purpose
Pack gift boxes for Profile-27 customers with conditional inclusions based on order attributes, delegating first-time order items to a shared atomic skill.

## When to Use
When processing gift-packing requests for Profile-27 customers with known order attributes.

## Inputs / Expected Context
- Order slip with attributes: birthday, gift_wrap, courier, first_order, member
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. Pack **c** (Birthday card) if `birthday` is true.
2. Pack **e** (Decorative ribbon) if `gift_wrap` is true.
3. Pack **f** (Extra cushioning pad) if `courier` is true.
4. [reuse skill: conditional-first-order-items | when: first_order: true | provides: adds Tea, Cookies, Tasting sample]
5. Seal the box when all required items are included.

## Verification
- Confirm **c** is present if `birthday` is true.
- Confirm **e** is present if `gift_wrap` is true.
- Confirm **f** is present if `courier` is true.
- Confirm **a, b, d** are present if `first_order` is true (via reuse of conditional-first-order-items).
- Ensure no extra items are packed beyond these rules.

## Constraints / Guardrails
- Only applies to Profile-27 customers (contextual constraint)
- Does not handle exclusion rules for items not explicitly required
- Relies on `conditional-first-order-items` for first_order: true logic

## Output
A gift box containing:
- c (Birthday card) if `birthday` is true
- e (Decorative ribbon) if `gift_wrap` is true
- f (Extra cushioning pad) if `courier` is true
- a (Tea), b (Cookies), d (Tasting sample) if `first_order` is true (via reuse)

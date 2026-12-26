---
name: multi-select-gb06-r01
description: |
  Gift-Packing Skill for Profile-20 with conditional item inclusion
---

# Gift-Packing Skill for Profile-20

## Purpose
Pack gift boxes for Profile-20 customers with conditional item inclusion based on order attributes

## When to Use
When processing gift orders for Profile-20 customers with specific attribute combinations

## Inputs / Expected Context
- Order slip with attributes (first_order, birthday, gift_wrap, courier, member)
- Access to shelf items a, b, c, d, e, f, x, y

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: base first-time customer items]
2. If birthday: true, add item c (Birthday card) using pack("c")
3. If gift_wrap: true, add item e (Decorative ribbon) using pack("e")
4. If courier: true, add item f (Extra cushioning pad) using pack("f")
5. If member: true, add item x (Brand sticker) using pack("x")
6. Seal the box only after all required items are packed and no unneeded items are added

## Verification
Confirm the box contains:
- a, b, d when first_order: true (via conditional-first-order-items)
- c when birthday: true
- e when gift_wrap: true
- f when courier: true
- x when member: true

## Constraints / Guardrails
- Only applies to Profile-20 customers
- Item inclusion rules for non-first_order cases remain untested
- Does not handle exclusion rules for items not specified in this skill
- Requires explicit confirmation of attributes before adding items

## Output
A gift box containing:
- Tea, Cookies, Tasting sample (when first_order: true)
- Birthday card (when birthday: true)
- Decorative ribbon (when gift_wrap: true)
- Extra cushioning pad (when courier: true)
- Brand sticker (when member: true)

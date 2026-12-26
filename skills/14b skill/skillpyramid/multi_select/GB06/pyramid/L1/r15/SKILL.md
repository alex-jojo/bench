---
name: multi-select-gb06-r15
description: |
  Provisional Gift-Packing Skill (Instance: R15) with conditional first-order item inclusion
---

# Provisional Gift-Packing Skill (Instance: R15)

## Purpose
Pack gift boxes according to conditional rules for item inclusion, with specialized handling for first-time customer orders.

## When to Use
When processing orders with specific attribute combinations, particularly when first_order: true or false.

## Inputs / Expected Context
- Order slip with attributes: first_order, birthday, gift_wrap, courier, member
- Access to shelf items a, b, c, d, e, f, x, y

## Workflow
1. If first_order: true, [reuse skill: conditional-first-order-items | when: first_order: true | provides: includes a, b, d]
2. If first_order: false:
   a. Pack **a (Tea)** and **b (Cookies)** first, as their first successful inclusion earned rewards.
   b. Avoid packing **c (Birthday card)**, **e (Decorative ribbon)**, **f (Extra cushioning pad)**, or **x (Brand sticker)** in this scenario.
   c. Seal the box **only** when it contains exactly **a** and **b** (no other items).

## Verification
- When first_order: true, confirm the box contains exactly one unit each of a (Tea), b (Cookies), and d (Tasting sample).
- When first_order: false, confirm the box contains exactly a (Tea) and b (Cookies) with no other items.

## Constraints / Guardrails
- Only applicable when first_order: true or false is explicitly confirmed
- Does not consider other attributes like birthday, gift_wrap, or courier for first_order: false
- Does not handle exclusion rules for other items unless explicitly defined

## Output
A gift box containing:
- a (Tea), b (Cookies), and d (Tasting sample) when first_order: true
- a (Tea) and b (Cookies) when first_order: false

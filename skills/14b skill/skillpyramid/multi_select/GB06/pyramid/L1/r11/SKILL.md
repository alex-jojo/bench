---
name: multi-select-gb06-r11
description: |
  Provisional Skill for Gift Packing with Conditional First-Order Item Inclusion
---

# Provisional Skill for Gift Packing

## Purpose
Pack gift boxes according to member status, courier delivery needs, and conditional first-order item inclusion, while avoiding unnecessary items.

## When to Use
When processing gift packing tasks with known order attributes (member, first_order, courier, birthday, gift_wrap).

## Inputs / Expected Context
- Order slip with attributes: member, first_order, courier, birthday, gift_wrap
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), y (Coaster)

## Workflow
1. Pack `b` (Cookies) and `a` (Tea) if `member` is true.  
2. [reuse skill: conditional-first-order-items | when: first_order: true | provides: includes a, b, d]  
3. Avoid `c` (Birthday card) and `e` (Decorative ribbon) when `birthday` is false and `gift_wrap` is false.  
4. Consider `y` (Coaster) and `f` (Extra cushioning pad) for `courier` delivery, but no definitive rule confirmed.  
5. Seal only when the box contains exactly one unit of required items (no extras).  

## Verification
- Confirm the box contains:
  - `a` and `b` if `member` is true
  - `a`, `b`, and `d` if `first_order` is true (via reuse of conditional-first-order-items)
  - No `c` or `e` when `birthday` is false and `gift_wrap` is false
  - No extra copies of any item

## Constraints / Guardrails
- Only applicable when order attributes are explicitly confirmed
- Does not handle exclusion rules for other items beyond `c` and `e`
- Does not override `member`-based requirements with `first_order`-based rules

## Output
A gift box containing:
- `a` (Tea) and `b` (Cookies) if `member` is true
- `a` (Tea), `b` (Cookies), and `d` (Tasting sample) if `first_order` is true
- No `c` or `e` when `birthday` is false and `gift_wrap` is false
- No other items unless explicitly required by other attributes

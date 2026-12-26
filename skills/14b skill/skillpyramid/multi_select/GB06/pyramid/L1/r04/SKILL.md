---
name: multi-select-gb06-r04
description: |
  Gift Box Packing Policy (Based on R04) with conditional first-order item inclusion
---

# Gift Box Packing Policy (Based on R04)

## Purpose
Pack gift boxes according to R04 rules, including conditional items for first-time customers.

## When to Use
When processing an order with attributes matching R04 (birthday: true, gift_wrap: true, courier: true).

## Inputs / Expected Context
- Order slip with attributes: birthday, gift_wrap, first_order, courier
- Shelf items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), d (Tasting sample)

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: pack a, b, d]
2. Pack `a`, `b`, and `c` if `birthday` is true.
3. Pack `e` if `gift_wrap` is true.
4. Seal the box after all required items are packed.

## Verification
- Confirm box contains:
  - a, b, d via reuse of conditional-first-order-items
  - a, b, c if birthday: true
  - e if gift_wrap: true
- Ensure no extra items are added

## Constraints / Guardrails
- Only applies to R04 trajectory (birthday: true, gift_wrap: true, courier: true)
- Does not handle unresolved items f, x, y
- First_order check must be explicitly confirmed
- Relies on conditional-first-order-items to handle first_order: true logic

## Output
A sealed gift box containing:
- a (Tea), b (Cookies), d (Tasting sample) via conditional-first-order-items
- a (Tea), b (Cookies), c (Birthday card) if birthday: true
- e (Decorative ribbon) if gift_wrap: true

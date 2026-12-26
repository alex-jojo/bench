---
name: multi-select-gb08-r12
description: |
  Gift-Packing Skill (Profile-12) with courier cushioning reuse
---

# Gift-Packing Skill (Profile-12)

## Purpose
Pack a gift box with items based on order attributes, including reuse for courier cushioning.

## When to Use
Triggered for gift-packing tasks with specific order attributes (first_order, gift_wrap, courier).

## Inputs / Expected Context
- Order slip with attributes: first_order, gift_wrap, courier
- Shelf access to items a (Tea), b (Cookies), e (Decorative ribbon)

## Workflow
1. Pack **`a` (Tea)** and **`b` (Cookies)** if `first_order` and `gift_wrap` are both **true**.
2. Pack **`e` (Decorative ribbon)** if `gift_wrap` is **true**.
3. If `courier` is **true**, [reuse skill: include-extra-cushioning-pad-for-courier | when: courier delivery requested | provides: adds item f (Extra cushioning pad)].
4. Seal the box once all required items are included.

## Verification
- Confirm the box contains:
  - `a` and `b` when `first_order` and `gift_wrap` are both true
  - `e` when `gift_wrap` is true
  - `f` when `courier` is true (via reuse)
- Ensure no extra units of any item are added beyond required conditions

## Constraints / Guardrails
- Only applies to gift-wrap and courier delivery scenarios
- Does not consider other attributes like birthday or member status
- Reuse reference for courier cushioning must be used explicitly

## Output
A gift box containing:
- `a` (Tea) and `b` (Cookies) if `first_order` and `gift_wrap` are true
- `e` (Decorative ribbon) if `gift_wrap` is true
- `f` (Extra cushioning pad) if `courier` is true (via reuse)

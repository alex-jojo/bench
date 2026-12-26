---
name: multi-select-gb10-r17
description: |
  Gift-Packing Skill (Provisional) with conditional packing delegation
---

# Gift-Packing Skill (Provisional)

## Purpose
Pack items based on order attributes, delegating conditional packing of `c` (Birthday card) and `f` (Extra cushioning pad) to a reusable skill.

## When to Use
- When handling gift box packing for orders with `birthday` or `courier` attributes

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean), `gift_wrap` (boolean)
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier | provides: conditional packing of c and f]
2. Pack items `d`, `e`, `a`, `b` in any order.
3. Seal the box when all required items are present.

## Verification
- Confirm presence of `c` in box when `birthday` is true
- Confirm presence of `f` in box when `courier` is true
- Confirm presence of `d`, `e`, `a`, `b` in box
- Ensure no other items are packed

## Constraints / Guardrails
- Only applies to items `c`, `f`, `d`, `e`, `a`, `b`
- Does not handle other packing rules or attributes beyond this scope
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- One unit each of `d`, `e`, `a`, `b`
- No other items in the box

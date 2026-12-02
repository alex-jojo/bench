---
name: multi-select-gb02-r09
description: |
  Gift-Packing Skill for Profile-27 with reusable ribbon/cushioning logic
---

# Gift-Packing Skill for Profile-27

## Purpose
Pack items based on order attributes, leveraging reusable logic for decorative ribbon and cushioning pad.

## When to Use
- When processing orders with attributes like birthday, gift_wrap, courier, or unconfirmed patterns

## Inputs / Expected Context
- Current order slip with attributes (birthday, gift_wrap, courier)
- Shelf access to items c (birthday card), e (decorative ribbon), f (cushioning pad), a (tea), b (cookies)

## Workflow
1. If `birthday` is true, pack one unit of `c` (birthday card)
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes | provides: packs e and f as needed]
3. Include `a` (tea) and `b` (cookies) if they align with unconfirmed patterns (e.g., standard items for birthdays)

## Verification
- Confirm `c` is present when `birthday` is true
- Confirm `e` is present when `gift_wrap` is true
- Confirm `f` is present when `courier` is true
- Ensure no other items are included unless explicitly allowed by unconfirmed patterns

## Constraints / Guardrails
- Only applies to items c, e, f, a, b
- Unconfirmed patterns for a and b may require additional validation
- Reuse reference handles e and f logic; does not override other packing rules

## Output
- Exactly one unit of `c` if `birthday` is true
- Exactly one unit of `e` if `gift_wrap` is true
- Exactly one unit of `f` if `courier` is true
- Optional inclusion of `a` and `b` based on unconfirmed patterns
- No other items in the box

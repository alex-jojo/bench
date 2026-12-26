---
name: multi-select-gb03-r13
description: |
  Gift Box Packing Skill (Profile-15) with conditional item delegation
---

# Gift Box Packing Skill (Profile-15)

## Purpose
Pack gift boxes with specific items based on order attributes, delegating birthday/gift wrap logic to a shared skill.

## When to Use
Triggered by any order requiring gift box packing with potential for birthday or gift wrap attributes.

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `first_order` (boolean), `member` (boolean)
- Shelf availability of items `c`, `e`, `d`, `a`, `b`, `x`

## Workflow
1. [reuse skill: conditional-inclusion-birthday-ribbon | when: birthday or gift_wrap | provides: include c and e as needed]
2. Pack one unit of `d` (Tasting sample) if `first_order` is true
3. Pack one unit of `a` (Tea) if `member` is true
4. Pack one unit of `b` (Cookies) if `first_order` is true
5. Exclude `x` (Brand sticker) and other items not specified by inclusion rules
6. Seal the box only when all required items are present and no extras are included

## Verification
- Confirm `c` is present when `birthday` is true
- Confirm `e` is present when `gift_wrap` is true
- Confirm `d` is present when `first_order` is true
- Confirm `a` is present when `member` is true
- Confirm `b` is present when `first_order` is true
- Ensure no extraneous items are included

## Constraints / Guardrails
- Only applies to items `c`, `e`, `d`, `a`, `b`, `x`
- Does not handle courier delivery impact or untested items `y` and `f`
- Assumes shelf availability of required items
- Requires correct implementation of delegated conditional logic

## Output
Exactly one unit each of required items (c, e, d, a, b as applicable) with no other items, sealed properly

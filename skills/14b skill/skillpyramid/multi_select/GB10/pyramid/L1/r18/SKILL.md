---
name: multi-select-gb10-r18
description: |
  Skill: Gift Box Packing Policy for Profile-30 with atomic reuse
---

# Gift Box Packing Policy for Profile-30

## Purpose
Pack items based on order attributes using a shared atomic skill for birthday and courier conditions, and specific rules for other items.

## When to Use
- When processing gift box packing for Profile-30 customers
- When `courier`, `gift_wrap`, `first_order`, or `member` attributes are relevant

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean), `gift_wrap` (boolean), `first_order` (boolean), `member` (boolean)
- Shelf items: `a`-`y` (as defined in the task)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: `birthday` or `courier` | provides: conditional packing of `c` and `f`]
2. If `gift_wrap` is true, pack item `e` (Decorative ribbon) exactly once.
3. If `first_order` is true, pack item `d` (Tasting sample) exactly once.
4. If `gift_wrap` or `first_order` is true, pack item `b` (Cookies) exactly once.
5. Seal the box only when all required items are present and no extras are added.

## Verification
- Confirm presence of `c` in box when `birthday` is true
- Confirm presence of `f` in box when `courier` is true
- Confirm presence of `e` when `gift_wrap` is true
- Confirm presence of `d` when `first_order` is true
- Confirm presence of `b` when `gift_wrap` or `first_order` is true
- Ensure no other items are packed

## Constraints / Guardrails
- Only applies to items `c`, `f`, `e`, `d`, and `b`
- Does not handle other packing rules or attributes outside this profile
- Cannot be used independently for full gift box packing without context

## Output
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- Exactly one unit of `e` (if `gift_wrap` is true)
- Exactly one unit of `d` (if `first_order` is true)
- Exactly one unit of `b` (if `gift_wrap` or `first_order` is true)
- No other items in the box

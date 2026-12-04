---
name: multi-select-gb10-r13
description: |
  Provisional Skill for Gift Box Packing (Profile-15) with conditional reuse
---

# Provisional Skill for Gift Box Packing (Profile-15)

## Purpose
Pack gift box with conditional items based on order attributes, reusing atomic rules for birthday card and cushioning pad.

## When to Use
- When processing gift box orders with known attributes (`birthday`, `gift_wrap`, `first_order`, `member`, `courier`)

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `first_order` (boolean), `member` (boolean), `courier` (boolean)
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier | provides: conditional packing of c and f]
2. Pack `e` (Decorative ribbon) if `gift_wrap` is **true** (confirmed in R13).
3. Pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) as part of a standard gift box (no attribute-specific rule confirmed).
4. Seal the box once all required items are included.

## Verification
- Confirm presence of `e` in box when `gift_wrap` is true
- Confirm presence of `a`, `b`, and `d` as standard items
- Ensure no unneeded items are packed
- Validate reuse reference execution for `c` and `f`

## Constraints / Guardrails
- Only applies to items `c`, `e`, `a`, `b`, `d` and their specific rules
- Does not handle other packing rules or attributes beyond those explicitly mentioned
- Cannot be used independently for full gift box packing without context

## Output
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- Exactly one unit of `e` (if `gift_wrap` is true)
- One unit each of `a`, `b`, and `d` as standard items
- No other items in the box

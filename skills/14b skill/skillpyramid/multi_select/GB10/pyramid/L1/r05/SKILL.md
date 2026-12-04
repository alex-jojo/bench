---
name: multi-select-gb10-r05
description: |
  Skill: Gift Box Packing for Profile-03 with conditional reuse
---

# Gift Box Packing for Profile-03

## Purpose
Pack items `a`, `b`, and `d` (Tea, Cookies, Tasting sample) under specific order attributes, with conditional reuse for birthday card and cushioning pad.

## When to Use
- When order attributes match: `birthday=true`, `member=true`, `first_order=false`, `gift_wrap=false`, `courier=false`
- When `birthday` or `courier` attributes require conditional items

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `member` (boolean), `first_order` (boolean), `gift_wrap` (boolean), `courier` (boolean)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier attributes are true | provides: conditional packing of `c` and `f`]
2. Pack items `a`, `b`, and `d` (Tea, Cookies, Tasting sample) as observed in the successful episode.
3. Seal the box when exactly these items are present, with no duplicates or extraneous items.

## Verification
- Confirm presence of `a`, `b`, and `d` in the box
- Confirm presence of `c` when `birthday` is true
- Confirm presence of `f` when `courier` is true
- Ensure no other items are packed

## Constraints / Guardrails
- Only applies to items `a`, `b`, `d`, `c`, and `f`
- Depends on `pack-birthday-card-and-cushioning` for conditional items
- Cannot be used independently for full gift box packing without context

## Output
- Exactly one unit of `a`, `b`, and `d` (Tea, Cookies, Tasting sample)
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- No other items in the box

---
name: multi-select-gb10-r09
description: |
  Provisional Gift-Packing Skill (Instance: R09) with shared birthday/courier handling
---

# Provisional Gift-Packing Skill (Instance: R09)

## Purpose
Pack gift box with conditional items based on order attributes, delegating birthday/courier rules to shared skill

## When to Use
- When processing gift orders with potential birthday or courier requirements
- When verifying item inclusion rules for untested attributes

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean), `gift_wrap` (boolean), `member` (boolean), `first_order` (boolean)
- Shelf items: a-f, x-y

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier | provides: conditional packing of c/f]
2. Avoid packing items not explicitly required by the order attributes.
3. Seal the box only when all required items are included and no extras.

## Verification
- Confirm presence of `c` in box when `birthday` is true (via shared skill)
- Confirm presence of `f` in box when `courier` is true (via shared skill)
- Ensure no other items are packed unless required by other attributes
- Validate box contains exactly one unit of each required item

## Constraints / Guardrails
- Only applies to items `c` and `f` via shared skill
- Other packing rules must be handled separately
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `c` (if `birthday` is true) via shared skill
- Exactly one unit of `f` (if `courier` is true) via shared skill
- No other items in the box unless required by other attributes

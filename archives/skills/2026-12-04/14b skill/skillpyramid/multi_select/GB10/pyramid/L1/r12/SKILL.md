---
name: multi-select-gb10-r12
description: |
  Gift Packing Skill (Instance: profile-16) with shared conditional packing
---

# Gift Packing Skill (Instance: profile-16)

## Purpose
Pack items `a` (Tea) and `b` (Cookies) unconditionally, and delegate conditional packing of `c` (Birthday card) and `f` (Extra cushioning pad) to a shared atomic skill based on order attributes.

## When to Use
- When order attributes match profile: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean)
- Shelf items: `a`, `b`, `f` available for packing

## Workflow
1. Pack one unit each of `a` (Tea) and `b` (Cookies)
2. [reuse skill: pack-birthday-card-and-cushioning | when: checking `birthday` and `courier` attributes | provides: conditional packing of `c` and `f`]
3. Seal the box using `seal()`

## Verification
- Confirm presence of `a` and `b` in box
- Confirm presence of `f` in box when `courier` is true
- Ensure no other items are packed (including `c` when `birthday` is false)

## Constraints / Guardrails
- Only applies to items `a`, `b`, and `f` (delegates `c` and `f` conditions to shared skill)
- Requires `courier=true` for `f` inclusion (handled by shared skill)
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `a` (Tea)
- Exactly one unit of `b` (Cookies)
- Exactly one unit of `f` (Extra cushioning pad) when `courier` is true
- No other items in the box

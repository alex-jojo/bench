---
name: multi-select-gb10-r03
description: |
  Gift-Packing Skill for Profile-09 with shared atomic operations
---

# Gift-Packing Skill for Profile-09

## Purpose
Pack gift box items based on order attributes, delegating birthday card and cushioning pad logic to a shared atomic skill.

## When to Use
- When processing orders for Profile-09 with potential `birthday` or `courier` attributes

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean), `gift_wrap` (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: `birthday` or `courier` attributes present | provides: conditional packing of c and f]
2. Pack `a` (Tea) and `b` (Cookies) if `gift_wrap: true` (tentative, untested)
3. Seal the box after all required items are added

## Verification
- Confirm presence of `c` in box when `birthday: true` (via shared skill)
- Confirm presence of `f` in box when `courier: true` (via shared skill)
- Confirm presence of `a` and `b` when `gift_wrap: true` (tentative)
- Ensure no other items are packed

## Constraints / Guardrails
- Only applies to items `c`, `f`, `a`, and `b`
- `a` and `b` inclusion under `gift_wrap: true` remains untested
- Shared skill only handles `c` and `f` packing logic
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `c` (if `birthday: true`) via shared skill
- Exactly one unit of `f` (if `courier: true`) via shared skill
- Possibly `a` and `b` (if `gift_wrap: true`)
- No other items in the box

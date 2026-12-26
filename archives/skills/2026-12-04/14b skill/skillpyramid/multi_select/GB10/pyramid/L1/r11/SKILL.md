---
name: multi-select-gb10-r11
description: |
  Skill: Gift Box Packing Policy (Provisional) with shared atomic rules
---

# Gift Box Packing Policy (Provisional)

## Purpose
Pack gift box items based on order attributes while reusing atomic rules for birthday cards and cushioning pads.

## When to Use
- When handling birthday orders (`birthday: true`)
- When courier delivery is requested (`courier: true`)
- When uncertain about first-time birthday order requirements

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean), `first_order` (boolean)
- Shelf inventory with items a-f, x, y

## Workflow
1. Pack `a` (Tea) and `b` (Cookies) if `birthday` is true and `first_order` is true (uncertain if universally applicable).  
2. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier | provides: conditional packing of c and f]  
3. Avoid packing `d` (Tasting sample), `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster).  
4. Seal the box only when all required items are included (e.g., `a`, `b`, `c`, `f` for R11's profile).

## Verification
- Confirm presence of `c` in box when `birthday` is true
- Confirm presence of `f` in box when `courier` is true
- Ensure `a` and `b` are packed only when `birthday` and `first_order` are both true
- Ensure no unneeded items (`d`, `e`, `x`, `y`) are packed

## Constraints / Guardrails
- Only applies to items `a`, `b`, `c`, `f` in this profile
- Uncertainty remains about `a`/`b` requirements for first-time birthdays
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- `a` and `b` (if `birthday` and `first_order` are both true)
- No other items in the box

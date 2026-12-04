---
name: multi-select-gb10-r19
description: |
  Provisional Skill for Gift Box Packing with Reused Birthday/Courier Rules
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift box items based on order attributes, reusing atomic rules for birthday card and cushioning pad.

## When to Use
- When processing gift box packing tasks with `birthday` and `courier` attributes

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad), y (Coaster)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: `birthday` or `courier` | provides: conditional packing of c/f]
2. Pack **a (Tea)** and **b (Cookies)** if `birthday` is true (observed in R19 with reward but task failed).
3. Avoid **y (Coaster)** and other non-rewarded items (e.g., R19 packed y but earned 0 reward).
4. Seal only after all required items are packed (verify presence of a, b, c, f as needed).

## Verification
- Confirm presence of `c` in box when `birthday` is true (via reused skill)
- Confirm presence of `f` in box when `courier` is true (via reused skill)
- Confirm presence of `a` and `b` when `birthday` is true
- Ensure no `y` or other unneeded items are packed

## Constraints / Guardrails
- Only applies to items a, b, c, f, y
- Does not handle other packing rules or attributes beyond `birthday`/`courier`
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `a` and `b` if `birthday` is true
- Exactly one unit of `c` if `birthday` is true (via reuse)
- Exactly one unit of `f` if `courier` is true (via reuse)
- No `y` or other unneeded items

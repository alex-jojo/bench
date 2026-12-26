---
name: multi-select-gb02-r12
description: |
  Gift-Packing Skill for Profile-20 with shared ribbon/cushioning logic
---

# Gift-Packing Skill for Profile-20

## Purpose
Pack items based on order attributes while delegating ribbon/cushioning logic to a shared capability

## When to Use
- For customer orders with specific first_order, birthday, gift_wrap, and courier attributes
- When following R12 packing rules for Profile-20

## Inputs / Expected Context
- Current order slip with attributes: first_order, birthday, gift_wrap, courier
- Access to shelf items a (Tea), b (Cookies), c (Birthday card), y (Coaster)
- Reuse of [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes | provides: ribbon/cushioning packing]

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes | provides: ribbon/cushioning packing]
2. If first_order is true, pack one unit each of a (Tea) and b (Cookies)
3. If gift_wrap is false, exclude y (Coaster)
4. If birthday is false, exclude c (Birthday card)
5. Do not pack d (Tasting sample), x (Brand sticker) unless further evidence supports inclusion

## Verification
- Confirm first_order triggers a and b packing
- Confirm gift_wrap=false excludes y
- Confirm birthday=false excludes c
- Verify ribbon/e and cushioning/f are handled by the shared skill
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Only applies to items a, b, c, y (others handled by shared skill)
- Requires explicit order attribute checks for first_order, gift_wrap, birthday
- Does not handle tasting samples, brand stickers, or decorative ribbon/cushioning directly
- Must be used with the shared ribbon/cushioning skill

## Output
- a (Tea) and b (Cookies) if first_order is true
- c (Birthday card) excluded when birthday is false
- y (Coaster) excluded when gift_wrap is false
- e (Ribbon) and f (Cushioning) handled by shared skill
- No other items included

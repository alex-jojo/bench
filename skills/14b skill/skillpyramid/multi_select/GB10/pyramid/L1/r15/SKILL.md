---
name: multi-select-gb10-r15
description: |
  Skill: Gift Box Packing Policy (Based on R15) with atomic reuse
---

# Gift Box Packing Policy (Based on R15)

## Purpose
Pack items based on order attributes using atomic subskills for specific conditions.

## When to Use
- When processing gift box packing for orders with attributes like `first_order`, `member`, `birthday`, `courier`, etc.

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `member` (boolean), `birthday` (boolean), `courier` (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if `first_order` is true.
2. Pack **x (Brand sticker)** if `member` is true.
3. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier | provides: pack c and f as needed]
4. Do not pack **e (Decorative ribbon)** unless `gift_wrap` is true.
5. Do not pack **y (Coaster)** unless any applicable condition (unspecified).

## Verification
- Confirm presence of `c` in box when `birthday` is true
- Confirm presence of `f` in box when `courier` is true
- Ensure no other items are packed beyond those specified in steps 1-5

## Constraints / Guardrails
- Only applies to items a, b, d, x, e, y, and relies on atomic subskills for c and f
- Cannot be used independently for full gift box packing
- `gift_wrap` and `y` (Coaster) rules remain unresolved in this context

## Output
- Exactly one unit of a, b, d (if `first_order` is true)
- Exactly one unit of x (if `member` is true)
- Exactly one unit of c (if `birthday` is true)
- Exactly one unit of f (if `courier` is true)
- No e or y unless their respective conditions are met

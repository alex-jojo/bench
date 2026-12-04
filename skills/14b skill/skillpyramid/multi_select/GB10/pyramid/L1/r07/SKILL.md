---
name: multi-select-gb10-r07
description: |
  Gift-Packing Skill for Profile-29 with shared atomic operations
---

# Gift-Packing Skill for Profile-29

## Purpose
Pack gift box for Profile-29 customers with conditional item inclusion based on order attributes, delegating core rules to shared atomic operations.

## When to Use
- When processing orders for Profile-29 customers
- When `birthday` or `courier` attributes are present in the order

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean), `member` (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: `birthday` or `courier` | provides: conditional packing of c/f]
2. Exclude `x` (Brand sticker) if `member` is false (confirmed by 0 reward when `member`: false in this episode)
3. Avoid adding unneeded items (e.g., `x`) even if they earn no reward
4. Seal only when the box contains exactly one unit of every required item (from shared skill and local rules) and no unneeded items

## Verification
- Confirm presence of `c` in box when `birthday`: true (via shared skill)
- Confirm presence of `f` in box when `courier`: true (via shared skill)
- Confirm absence of `x` when `member`: false
- Ensure no other items are packed beyond those required by shared skill and local rules

## Constraints / Guardrails
- Only applies to items `c`, `f`, and `x` (others remain unresolved)
- Delegates core conditional packing to shared skill `pack-birthday-card-and-cushioning`
- Cannot be used independently for full gift box packing (requires additional rules)
- Task failure may indicate missing items beyond this skill's scope (e.g., `e` possibly required when `gift_wrap`: true)

## Output
- Exactly one unit of `c` (if `birthday`: true) via shared skill
- Exactly one unit of `f` (if `courier`: true) via shared skill
- Absence of `x` when `member`: false
- No other items in the box beyond required items

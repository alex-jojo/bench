---
name: multi-select-gb10-r10
description: |
  Provisional Gift-Packing Skill (Instance: profile-28) with shared atomic rules
---

# Provisional Gift-Packing Skill (Instance: profile-28)

## Item Inclusion Rules
- **a (Tea)**: Required when `gift_wrap` is true (observed in R10). Uncertain if other attributes (e.g., `first_order`) influence this.
- **b (Cookies)**: Required when `gift_wrap` is true (observed in R10). Uncertain if other attributes (e.g., `first_order`) influence this.
- **f (Extra cushioning pad)**: Required when `courier` is true (observed in R10). No evidence for exclusion under this condition.
- **c (Birthday card)**: Not required when `birthday` is false (R10). No evidence for inclusion under other conditions.
- **d (Tasting sample)**: Not required in this profile. No evidence for inclusion.
- **e (Decorative ribbon)**: Not required in this profile. No evidence for inclusion.
- **x (Brand sticker)**: Not required in this profile. No evidence for inclusion.
- **y (Coaster)**: Not required in this profile. No evidence for inclusion.

## Procedure
1. [reuse skill: pack-birthday-card-and-cushioning | when: `birthday` or `courier` | provides: conditional packing of `c` and `f`]
2. Pack **b (Cookies)** and **a (Tea)** when `gift_wrap` is true.
3. Seal the box after packing exactly one unit of each required item.

## Uncertainties
- No evidence confirms whether `first_order` or `member` status affects item inclusion.
- No data rules out other items (e.g., `e`, `x`) under different attribute combinations.
- A single example cannot establish always/never rules; further observations are needed.
```

```text
name: pack-birthday-card-and-cushioning
description: Atomic skill for conditional packing of birthday card and cushioning pad

# Pack Birthday Card and Cushioning Pad

## Purpose
Pack item `c` (Birthday card) when `birthday` is true, and item `f` (Extra cushioning pad) when `courier` is true based on order attributes.

## When to Use
- When `birthday` is true (requires `c`)
- When `courier` is true (requires `f`)

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean)

## Workflow
1. Check if `birthday` is true. If yes, pack item `c` (Birthday card) exactly once.
2. Check if `courier` is true. If yes, pack item `f` (Extra cushioning pad) exactly once.
3. Do not pack any other items.

## Verification
- Confirm presence of `c` in box when `birthday` is true
- Confirm presence of `f` in box when `courier` is true
- Ensure no other items are packed

## Constraints / Guardrails
- Only applies to items `c` and `f`
- Does not handle other packing rules or attributes
- Cannot be used independently for full gift box packing

## Output
- Exactly one unit of `c` (if `birthday` is true)
- Exactly one unit of `f` (if `courier` is true)
- No other items in the box

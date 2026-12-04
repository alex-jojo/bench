---
name: multi-select-gb10-r08
description: |
  Gift-Packing Skill for Profile-22 (Trajectory R08) with conditional item delegation
---

# Gift-Packing Skill for Profile-22 (Trajectory R08)

## Purpose
Pack a predefined set of items (a, b, d, f) for a specific customer profile, with conditional delegation of birthday card and cushioning pad rules.

## When to Use
- For observed profile: `first_order=true`, `member=true`, `courier=true`, `birthday=false`, `gift_wrap=false`

## Inputs / Expected Context
- Order attributes: `first_order=true`, `member=true`, `courier=true`, `birthday=false`, `gift_wrap=false`
- Shelf items: a (Tea), b (Cookies), d (Tasting sample)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier | provides: conditional packing of c and f]
2. Pack **b (Cookies)**, **a (Tea)**, and **d (Tasting sample)** in any order.
3. Seal the box when all required items are included, with no extras.

## Verification
- Confirm presence of `f` in box (courier=true)
- Confirm presence of `b`, `a`, and `d` in box
- Ensure no other items are packed (e.g., c, e, x, y)

## Constraints / Guardrails
- Only applies to observed profile attributes
- Depends on `pack-birthday-card-and-cushioning` for c/f handling
- Does not handle other packing rules or attribute combinations

## Output
- Box containing [b, a, d, f] (with f added via reuse skill)
- No other items present
- Task success confirmed when all items are packed correctly

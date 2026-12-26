---
name: multi-select-gb03-r09
description: |
  Provisional Gift-Packing Skill (Based on R09) with conditional item inclusion
---

# Provisional Gift-Packing Skill (Based on R09)

## Purpose
Pack gift boxes with items based on order attributes and specific contextual rules, delegating conditional logic to a shared capability.

## When to Use
Used during gift packing when evaluating item inclusion based on order attributes (birthday, gift_wrap, courier) and specific contextual rules for first_order, member status, and item-specific constraints.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`, `first_order`, `member`
- Shelf items available for inclusion
- Historical reward data for item inclusions

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: conditional item inclusion for c, e, f]
2. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if **first_order** is true and **gift_wrap** is true (based on observed patterns in R09).
3. Exclude **y (Coaster)** unless additional conditions (not observed in this profile) are met, as including it resulted in 0 reward and task failure.
4. Seal the box only when the box contains exactly one unit of the required items (a, b, d, and any conditionally included items from step 1) and no others.

## Verification
- Confirm that item `c` is included when `birthday` is true (via shared skill).
- Confirm that item `e` is included when `gift_wrap` is true (via shared skill).
- Confirm that item `f` is included when `courier` is true (via shared skill).
- Ensure **a, b, d** are included when `first_order` and `gift_wrap` are both true.
- Ensure **y** is excluded in this profile (member=true, first_order=true, gift_wrap=true, courier=true, birthday=false).

## Constraints / Guardrails
- The shared skill `conditional-item-inclusion` handles only `birthday`, `gift_wrap`, and `courier` attributes.
- Exclusion of **y** is specific to this profile and not generalized.
- **a, b, d** inclusion depends on `first_order` and `gift_wrap` combinations not covered by the shared skill.

## Output
A gift box containing:
- Items from `conditional-item-inclusion` (c, e, f as needed)
- a, b, d if `first_order` and `gift_wrap` are true
- No y (Coaster) in this profile
- Exactly one unit of each required item, sealed properly

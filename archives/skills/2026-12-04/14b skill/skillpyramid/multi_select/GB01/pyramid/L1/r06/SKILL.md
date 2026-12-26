---
name: multi-select-gb01-r06
description: |
  Skill: Gift Box Packing for Profile-23 with core rule delegation
---

# Gift Box Packing for Profile-23

## Purpose
Pack gift box with profile-specific items and delegate core attribute-based inclusions to shared rules.

## When to Use
Used for gift box packing when order slip specifies Profile-23 requirements and attributes like `birthday`, `gift_wrap`, or `courier` are present.

## Inputs / Expected Context
- Order slip with `birthday`, `first_order`, `gift_wrap`, and `courier` attributes
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample)
- Access to `core-packing-rules` for attribute-based inclusions

## Workflow
1. [reuse skill: core-packing-rules | when: birthday, gift_wrap, courier attributes present | provides: packs c, e, f as needed]
2. Pack **d (Tasting sample)** if `first_order` is true
3. Pack **a (Tea)** and **b (Cookies)** as observed in R06
4. Seal the box only when all required items are included (per policy)

## Verification
- Confirm presence of item c (via core rules) when `birthday` is true
- Confirm presence of item d when `first_order` is true
- Confirm presence of items a and b as observed in R06
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Delegates c, e, f packing to `core-packing-rules`; does not handle those items directly
- Assumes `core-packing-rules` is available and correctly implemented
- Does not validate or modify items handled by the core rules

## Output
Gift box containing:
- c (Birthday card) if `birthday` is true
- e (Decorative ribbon) if `gift_wrap` is true
- f (Extra cushioning pad) if `courier` is true
- d (Tasting sample) if `first_order` is true
- a (Tea) and b (Cookies) as per R06

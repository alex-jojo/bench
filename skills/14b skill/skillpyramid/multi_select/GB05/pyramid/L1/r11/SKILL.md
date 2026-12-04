---
name: multi-select-gb05-r11
description: |
  Provisional Skill for Gift Box Packing with Conditional Item Inclusion
---

# Provisional Gift Box Packing with Conditional Items

## Purpose
Pack a gift box using standard conditional item inclusion logic for c, e, f and observed inclusion of a, b under specific order conditions.

## When to Use
When packing gift boxes where `birthday=true` and `gift_wrap=true`, with observed but unverified inclusion of non-standard items a (Tea) and b (Cookies).

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon)
- Observed packing pattern from R11 trajectory

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: inclusion of c, e, f based on attributes]
2. Pack `a` (Tea) and `b` (Cookies) as observed in R11 trajectory (requires verification with additional examples)
3. Seal the box once required items are added

## Verification
- Confirm standard items c, e, f are included per conditional-gift-item-inclusion rules
- Verify presence of a and b matches observed R11 trajectory
- Ensure no unaccounted items are added

## Constraints / Guardrails
- Only applies to order conditions with `birthday=true` and `gift_wrap=true`
- a and b inclusion is unverified and requires further validation
- Does not handle items d, x, y
- Relies on conditional-gift-item-inclusion for standard item logic

## Output
A gift box containing:
- c (Birthday card) if `birthday=true`
- e (Decorative ribbon) if `gift_wrap=true`
- a (Tea) and b (Cookies) as observed in R11 trajectory
- f (Extra cushioning pad) if `courier=true` (via conditional-gift-item-inclusion)

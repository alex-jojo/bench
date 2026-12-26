---
name: multi-select-gb02-r14
description: |
  Provisional Skill for Gift Box Packing with Decorative Ribbon and Cushioning Pad Delegation
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift box items based on order attributes, delegating ribbon and cushioning pad logic to a shared atomic skill.

## When to Use
- When processing an order with potential gift wrapping or courier delivery needs
- When provisional rules for base items (a, b, d) apply

## Inputs / Expected Context
- Current order slip with `birthday`, `courier`, and `gift_wrap` attributes
- Access to shelf items (a-f, x-y)
- [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes are present | provides: packs e and f as needed]

## Workflow
1. Pack `c` (Birthday card) if `birthday` is true.
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes are present | provides: packs e and f as needed]
3. Pack `a`, `b`, and `d` as part of a base set (observed in R14), but no definitive rule is confirmed due to limited data.  
4. Seal the box once all required items are packed.  

## Verification
- Confirm that `c` is present when `birthday` is true
- Confirm that `e` is present when `gift_wrap` is true
- Confirm that `f` is present when `courier` is true
- Ensure no other items are included beyond those explicitly packed

## Constraints / Guardrails
- Base items `a`, `b`, and `d` are included provisionally with uncertainty
- Does not handle other packing rules or attributes outside this scope
- Must be used with explicit verification for base items

## Output
- `c` if `birthday` is true
- `e` if `gift_wrap` is true
- `f` if `courier` is true
- `a`, `b`, and `d` as provisional base items

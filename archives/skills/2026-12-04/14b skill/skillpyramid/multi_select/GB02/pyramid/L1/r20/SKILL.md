---
name: multi-select-gb02-r20
description: |
  Skill: Gift Box Packing Policy (Provisional) with local ribbon/cushioning logic
---

# Gift Box Packing Policy (Provisional)

## Purpose
Pack gift box items based on order attributes, implementing ribbon/cushioning logic locally

## When to Use
- When processing gift box orders with known gift_wrap and courier attributes
- When following trajectory R20 packing patterns

## Inputs / Expected Context
- Current order slip with gift_wrap and courier attributes
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)
- [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes | provides: pack e and f as needed]

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes | provides: pack e and f as needed]
2. Pack **a (Tea)** and **b (Cookies)** if gift_wrap is true (tentative) 
3. Seal the box when all required items are included

## Verification
- Confirm that e is present in the box when gift_wrap is true
- Confirm that f is present in the box when courier is true
- Confirm a and b are included if gift_wrap is true (tentative)
- Ensure no other items are included beyond required ones

## Constraints / Guardrails
- Only applies to items a, b, e, f (others have no rules)
- Tentative rules for a/b may require additional validation
- Does not handle birthday card (c) inclusion logic
- Must be used with local ribbon/cushioning implementation for e/f

## Output
- Exactly one unit of e if gift_wrap is true
- Exactly one unit of f if courier is true
- Exactly one unit of a and b if gift_wrap is true (tentative)
- No other items in the box

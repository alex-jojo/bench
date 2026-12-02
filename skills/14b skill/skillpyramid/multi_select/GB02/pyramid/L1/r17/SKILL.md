---
name: multi-select-gb02-r17
description: |
  Gift Packing Skill (Provisional) with shared ribbon/cushioning logic
---

# Gift Packing Skill (Provisional)

## Purpose
Pack items based on order attributes, delegating ribbon/cushioning logic to a shared skill

## When to Use
- When processing gift boxes with potential gift wrapping or courier delivery
- When order slip includes attributes: gift_wrap, courier, first_order, birthday, member

## Inputs / Expected Context
- Current order slip with gift_wrap, courier, first_order, birthday, member attributes
- Access to shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), x (Brand sticker), y (Coaster)
- Access to shared skill: pack-decorative-ribbon-and-cushioning-pad

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap is true or courier is true | provides: packs e and f as needed]
2. Pack **a (Tea)** and **b (Cookies)** (no attribute dependency confirmed)  
3. Exclude **c (Birthday card)** if `birthday` is false  
4. Do not pack **d, x, y** unless additional attributes (e.g., `member`, `first_order`) suggest inclusion (untested)  

## Verification
- Confirm e is present when gift_wrap is true (via shared skill)
- Confirm f is present when courier is true (via shared skill)
- Confirm a and b are included as per step 2
- Confirm c is excluded when birthday is false
- Ensure d, x, y are excluded unless new attributes suggest inclusion

## Constraints / Guardrails
- Only applies to items a, b, c, d, x, y (e and f handled by shared skill)
- Does not handle other packing rules or attributes beyond those explicitly mentioned
- Must be used as a component of broader packing policies
- Provisional rules require validation with additional examples

## Output
- Exactly one unit of e (if gift_wrap is true) and/or f (if courier is true) via shared skill
- One unit each of a (Tea) and b (Cookies)
- Exclusion of c (Birthday card) when birthday is false
- Exclusion of d, x, y unless new attributes suggest inclusion

---
name: multi-select-gb02-r01
description: |
  Provisional Skill for Profile-13 with shared ribbon/cushioning logic
---

# Provisional Skill for Profile-13

## Purpose
Pack items a (Tea), b (Cookies), and e (Decorative ribbon) based on order attributes, with shared logic for ribbon and cushioning.

## When to Use
- When handling orders for Profile-13 with gift_wrap or courier attributes

## Inputs / Expected Context
- Current order slip with `gift_wrap`, `courier`, and `first_order` attributes
- Access to shelf items a (Tea), b (Cookies), e (Decorative ribbon), and x (Brand sticker)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** when `first_order` is true and `gift_wrap` is true.  
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes apply | provides: packs e when gift_wrap is true and f when courier is true]
3. Do **not** pack **x (Brand sticker)**.  
4. Seal the box **only** when it contains exactly one unit of **a**, **b**, and **e**.  

## Verification
- Confirm that **a**, **b**, and **e** are present when `first_order` and `gift_wrap` are true
- Confirm that **x** is not included
- Ensure **f** is included if `courier` is true (via reuse reference)
- Verify box matches sealing criteria

## Constraints / Guardrails
- Only applies to items a, b, e, and x
- Does not handle other packing rules or attributes
- Must be used as a component of broader packing policies

## Output
- Exactly one unit of **a** and **b** when `first_order` and `gift_wrap` are true
- Exactly one unit of **e** when `gift_wrap` is true
- Exactly one unit of **f** when `courier` is true
- No **x** in the box

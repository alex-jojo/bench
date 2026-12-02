---
name: multi-select-gb02-r07
description: |
  Provisional Skill for Gift Box Packing with Reuse
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack tea (a), cookies (b), and delegate decorative ribbon (e) and cushioning pad (f) based on gift_wrap and courier attributes.

## When to Use
- When profile-12 applies (first_order=true, gift_wrap=true)
- When gift_wrap or courier attributes require specific items

## Inputs / Expected Context
- Current order slip with gift_wrap, first_order, and courier attributes
- Access to shelf items a (Tea), b (Cookies)
- [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes | provides: e/f packing]

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `gift_wrap` is true and `first_order` is true.  
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes | provides: e/f packing]  
3. Seal the box after adding these items.  

## Verification
- Confirm that **a** and **b** are present when `gift_wrap` and `first_order` are both true  
- Confirm that **e** is present when `gift_wrap` is true (via reuse)  
- Confirm that **f** is present when `courier` is true (via reuse)  
- Ensure no other items are included  

## Constraints / Guardrails
- Only applies to profile-12 (first_order=true, gift_wrap=true)  
- Relies on [reuse skill: pack-decorative-ribbon-and-cushioning-pad] for e/f handling  
- No claims about dependencies on `member`, `birthday`, or other attributes  
- Alternative explanations remain possible without additional trajectories  

## Output
- Exactly one unit of **a** and **b** if `gift_wrap` and `first_order` are true  
- Exactly one unit of **e** if `gift_wrap` is true (via reuse)  
- Exactly one unit of **f** if `courier` is true (via reuse)  
- No other items in the box

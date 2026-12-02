---
name: multi-select-gb01-r16
description: |
  Gift Packing Skill for Profile-14 with core rule delegation
---

# Gift Packing Skill for Profile-14

## Purpose
Pack profile-specific items (a, b, d) while delegating universal rules for c, e, f to core-packing-rules.

## When to Use
Used for gift box assembly when:
- `first_order` is true (triggers d)
- `gift_wrap` is true (triggers a, b, and delegated e)
- `birthday` is true (delegated c)
- `courier` is true (delegated f)

## Inputs / Expected Context
- Order slip with `first_order`, `gift_wrap`, `birthday`, and `courier` attributes
- Access to shelf items a, b, d
- Access to core-packing-rules for c, e, f

## Workflow
1. Pack **d (Tasting sample)** if `first_order`=true  
2. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: c/e/f inclusion]  
3. Pack **a (Tea)** and **b (Cookies)** if `gift_wrap`=true  
4. Seal the box after all required items are packed

## Verification
- Confirm presence of d when `first_order`=true  
- Confirm presence of a and b when `gift_wrap`=true  
- Verify core-packing-rules handles c (if birthday=true), e (if gift_wrap=true), and f (if courier=true)  
- Ensure no extra copies of any items are added  

## Constraints / Guardrails
- Only handles items a, b, d directly  
- Relies on core-packing-rules for c, e, f  
- Does not validate or modify items outside its scope  
- Must be used with core-packing-rules for complete packing  

## Output
- Exactly one unit of d (if first_order=true)  
- Exactly one unit each of a and b (if gift_wrap=true)  
- Items c, e, f added by core-packing-rules based on their attributes  
- Sealed box with no extraneous items

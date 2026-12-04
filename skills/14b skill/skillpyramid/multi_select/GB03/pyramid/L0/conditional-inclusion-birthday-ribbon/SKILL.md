---
name: conditional-inclusion-birthday-ribbon
description: |
  Handles inclusion of Birthday card (c) when `birthday` is true and Decorative ribbon (e) when `gift_wrap` is true.
---

# Conditional Item Inclusion for Birthday and Gift Wrap  

## Purpose  
Automatically include `c` (Birthday card) if `birthday` is true, and `e` (Decorative ribbon) if `gift_wrap` is true, based on order attributes.  

## When to Use  
Triggered by the presence of `birthday: true` or `gift_wrap: true` in the order slip.  

## Inputs / Expected Context  
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean).  
- Shelf availability of items `c` and `e`.  

## Workflow  
1. Check if `birthday` is true. If yes, pack one unit of `c` (Birthday card).  
2. Check if `gift_wrap` is true. If yes, pack one unit of `e` (Decorative ribbon).  
3. Do not include any other items.  

## Verification  
- Confirm that `c` is present in the box when `birthday` is true.  
- Confirm that `e` is present in the box when `gift_wrap` is true.  
- Ensure no extraneous items are included.  

## Constraints / Guardrails  
- Only applies to items `c` and `e`.  
- Does not handle other items or attributes (e.g., `first_order`, `courier`).  
- Assumes shelf availability of required items.  

## Output  
Exactly one unit of `c` (if `birthday: true`) and/or `e` (if `gift_wrap: true`), with no other items.

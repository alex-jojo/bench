---
name: multi-select-gb03-r01
description: |
  Gift-Packing Skill for Profile-01 with conditional item delegation
---

# Gift-Packing Skill for Profile-01

## Purpose  
Pack required items `a` (Tea) and `b` (Cookies) while delegating conditional inclusion of `c` (Birthday card) and `e` (Decorative ribbon) to a shared logic.

## When to Use  
Triggered by the observed profile: `birthday: true`, `member: false`, `first_order: false`, `gift_wrap: false`, `courier: false`.

## Inputs / Expected Context  
- Order attributes: `birthday`, `gift_wrap` (boolean).  
- Shelf availability of `a`, `b`, `c`, `e`.  

## Workflow  
1. Pack exactly one unit of `a` (Tea) and `b` (Cookies).  
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` is true | provides: conditional inclusion of `c` or `e`]  
3. Seal the box only when `a` and `b` are present, and no extraneous items are added.  

## Verification  
- Confirm `a` and `b` are packed and rewarded.  
- Ensure `c` and `e` are only included if `birthday` or `gift_wrap` is true (via reuse).  
- Validate no other items are present.  

## Constraints / Guardrails  
- Only applies to the observed profile where `birthday` and `gift_wrap` are false (thus, `c` and `e` are excluded by default).  
- Relies on `conditional-inclusion-birthday-ribbon` for dynamic inclusion logic.  
- Assumes shelf availability of required items.  

## Output  
Exactly one unit of `a` and `b`, with no other items (unless `birthday` or `gift_wrap` is true, handled by the reused skill).

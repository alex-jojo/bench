---
name: multi-select-gb03-r14
description: |
  Provisional Skill for Gift Box Packing with Conditional Reuse
---

# Provisional Skill for Gift Box Packing with Conditional Reuse

## Purpose  
Pack gift box items based on observed conditions, delegating birthday card and ribbon inclusion to a shared logic.

## When to Use  
Triggered by gift box packing tasks with observed conditions in order slips.

## Inputs / Expected Context  
- Order attributes: `gift_wrap` (boolean), `first_order` (boolean), `birthday` (boolean).  
- Shelf availability of items `a` (Tea), `b` (Cookies), `d` (Tasting sample).  

## Workflow  
1. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` | provides: includes `c` (Birthday card) if `birthday: true`, and `e` (Decorative ribbon) if `gift_wrap: true`]  
2. Pack item `d` (Tasting sample) if `gift_wrap` is true.  
3. Pack items `a` (Tea) and `b` (Cookies) if `first_order` is true and `gift_wrap` is true (tentative).  
4. Seal the box once all required items are included (no excess or missing items).  

## Verification  
- Confirm that `c` is present when `birthday` is true (via reused skill).  
- Confirm that `e` is present when `gift_wrap` is true (via reused skill).  
- Confirm `d` is included when `gift_wrap` is true.  
- Confirm `a` and `b` are included when `first_order: true` and `gift_wrap: true`.  
- Ensure no extraneous items are included.  

## Constraints / Guardrails  
- Only applies to items `a`, `b`, `d` (local logic) and relies on shared skill for `c`/`e`.  
- Does not handle other attributes like `member` or `courier`.  
- Assumes shelf availability of required items.  

## Output  
Exactly one unit of `d` (if `gift_wrap: true`), `a`/`b` (if `first_order: true` and `gift_wrap: true`), plus outputs from reused skill for `c`/`e`.

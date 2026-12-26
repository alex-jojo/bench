---
name: multi-select-gb03-r09
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Purpose
Pack items based on order attributes, delegating birthday/ribbon logic to a shared component.

## When to Use
Triggered by order attributes: `first_order`, `courier`, `gift_wrap`, `birthday`.

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `courier` (boolean), `gift_wrap` (boolean), `birthday` (boolean).
- Shelf availability of items `a`, `b`, `d`, `f`, `y`.

## Workflow
1. Pack **a**, **b**, and **d** if `first_order` is true.  
2. Pack **f** if `courier` is true.  
3. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` is true | provides: conditional inclusion of `c` and `e`]  
4. Do **not** pack **y** if `gift_wrap` is true.  
5. Seal the box only when all required items are included and no unneeded items are present.  

## Verification
- Confirm that **a**, **b**, **d** are present when `first_order` is true.  
- Confirm that **f** is present when `courier` is true.  
- Confirm that **c** is present when `birthday` is true (via reuse).  
- Confirm that **e** is present when `gift_wrap` is true (via reuse).  
- Confirm **y** is excluded when `gift_wrap` is true.  
- Ensure no extraneous items are included.  

## Constraints / Guardrails
- Only applies to items `a`, `b`, `d`, `f`, `y`, `c`, `e`.  
- Delegates `c` and `e` inclusion to `conditional-inclusion-birthday-ribbon`.  
- Assumes shelf availability of required items.  

## Output
Exactly one unit of **a**, **b**, **d** (if `first_order: true`), **f** (if `courier: true`), **c** (if `birthday: true`), **e** (if `gift_wrap: true`), with **y** excluded if `gift_wrap: true`, and no other items.

---
name: multi-select-gb01-r07
description: |
  Provisional Gift-Packing Skill for Store Instance with conditional item inclusion
---

# Provisional Gift-Packing Skill for Store Instance

## Purpose
Provisionally pack gift boxes with items based on order attributes, delegating conditional inclusion of `c`, `e`, and `f` to a reusable atomic skill.

## When to Use
Used during gift box packing when order attributes (`birthday`, `gift_wrap`, `courier`) are present and require conditional item inclusion.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`, `first_order` (boolean values)
- Access to shelf inventory for items `a`, `b`, `c`, `e`, `f`, `x`, `y`

## Workflow
1. **Delegate conditional item inclusion:**  
   [reuse skill: conditional-item-inclusion | when: order attributes `birthday`, `gift_wrap`, or `courier` are true | provides: inclusion of `c`, `e`, or `f` based on their respective attributes]

2. **Check for `first_order` and `gift_wrap`:**  
   - If both are true, pack one unit of `a` (Tea) and `b` (Cookies).  

3. **Seal the box** only when all required items are included (no extras).  

## Verification
- Confirm that `c`, `e`, and `f` are included based on their respective attributes via the `conditional-item-inclusion` skill.  
- Confirm `a` and `b` are present if `first_order` and `gift_wrap` are both true.  
- Ensure no extraneous items are added beyond those governed by the conditions.  

## Constraints / Guardrails
- Does not handle items `x` and `y` (no evidence of inclusion rules).  
- `a` and `b` inclusion depends on unconfirmed conditions (`first_order` and `gift_wrap`).  
- Does not override other packing rules outside the scope of this skill.  

## Output
A gift box containing:  
- `c`, `e`, or `f` based on `birthday`, `gift_wrap`, or `courier` attributes (via reuse).  
- `a` and `b` if `first_order` and `gift_wrap` are both true.  
- No extraneous items.

---
name: multi-select-gb03-r02
description: |
  Gift-Packing Skill for Profile-16 with conditional item delegation
---

# Gift-Packing Skill for Profile-16

## Purpose  
Pack items based on order attributes, delegating birthday/gift-wrap conditions to a dedicated subskill.

## When to Use  
Triggered by Profile-16 gift-packing requirements with dynamic item inclusion based on order attributes.

## Inputs / Expected Context  
- Order attributes: `courier`, `first_order`, `member`, `birthday`, `gift_wrap`  
- Shelf availability of items `a`, `b`, `f`, `c`, `e`, `x`  

## Workflow  
1. Pack `a` (Tea) and `b` (Cookies) if `courier` is true or `first_order`/`member` are true.  
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: birthday or gift_wrap attributes | provides: conditional inclusion of c and e]  
3. Include `f` (Extra cushioning pad) only if `courier` is true.  

## Verification  
- Confirm `a` and `b` are packed when `courier` is true or `first_order`/`member` are true.  
- Confirm `f` is present when `courier` is true.  
- Validate `c` and `e` are included only when their respective attributes are true via the delegated subskill.  

## Constraints / Guardrails  
- Only applies to items `a`, `b`, `f`, `c`, `e`, `x`  
- Assumes shelf availability of required items  
- Delegation to `conditional-inclusion-birthday-ribbon` handles birthday/gift-wrap logic exclusively  

## Output  
Box containing:  
- `a` and/or `b` based on `courier`, `first_order`, or `member`  
- `f` if `courier` is true  
- `c` if `birthday` is true  
- `e` if `gift_wrap` is true

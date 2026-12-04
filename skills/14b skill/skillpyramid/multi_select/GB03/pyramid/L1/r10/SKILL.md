---
name: multi-select-gb03-r10
description: |
  Gift Packing Skill for Profile-28 with conditional item inclusion delegation
---

# Gift Packing Skill for Profile-28

## Purpose  
Pack items based on order attributes, delegating birthday card and ribbon inclusion to a shared logic skill.

## When to Use  
Triggered by profile-28 order attributes including `first_order`, `courier`, `gift_wrap`, and `birthday`.

## Inputs / Expected Context  
- Order attributes: `first_order` (boolean), `courier` (boolean), `gift_wrap` (boolean), `birthday` (boolean)  
- Shelf availability of items `d` (Tasting sample), `f` (Extra cushioning pad), `c` (Birthday card), `e` (Decorative ribbon)  

## Workflow  
1. **Pack required items** based on observed conditions:  
   - Add `d` (Tasting sample) if `first_order` is true.  
   - Add `f` (Extra cushioning pad) if `courier` or `gift_wrap` is true.  
   - [reuse skill: conditional-inclusion-birthday-ribbon | when: birthday or gift_wrap attributes present | provides: includes c and e as needed]  
2. **Seal** the box only when all required items are included and no extraneous items are present.  

## Verification  
- Confirm that `d` is present when `first_order` is true.  
- Confirm that `f` is present when `courier` or `gift_wrap` is true.  
- Confirm that the [reuse skill: conditional-inclusion-birthday-ribbon] correctly includes `c` and/or `e` based on order attributes.  
- Ensure no extraneous items are included.  

## Constraints / Guardrails  
- Only applies to items `d`, `f`, and delegates to shared logic for `c`/`e`.  
- Assumes shelf availability of required items.  
- Does not handle other items or attributes (e.g., `member`).  

## Output  
Exactly one unit of `d` (if `first_order: true`), `f` (if `courier` or `gift_wrap: true`), and any items included via [reuse skill: conditional-inclusion-birthday-ribbon].

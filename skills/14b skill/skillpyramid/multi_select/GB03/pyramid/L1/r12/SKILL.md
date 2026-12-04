---
name: multi-select-gb03-r12
description: |
  Gift-Packing Skill for Profile-14 with conditional item delegation
---

# Gift-Packing Skill for Profile-14

## Purpose  
Pack items based on gift_wrap, first_order, and member status, with conditional inclusion of `c` (Birthday card) and `e` (Decorative ribbon) delegated to a shared logic.

## When to Use  
Triggered by gift_wrap: true, first_order: true, and member: true in the order slip.

## Inputs / Expected Context  
- Order attributes: `gift_wrap` (boolean), `first_order` (boolean), `member` (boolean).  
- Shelf availability of items `a`, `b`, `d`, and `e`.  

## Workflow  
1. Pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when `gift_wrap` is true and `first_order` is true.  
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: birthday or gift_wrap attributes are true | provides: conditional inclusion of `c` and `e`]  
3. Seal the box after adding exactly one unit of each required item.  

## Verification  
- Confirm `a`, `b`, and `d` are present when `gift_wrap` and `first_order` are true.  
- Confirm `c` is present when `birthday` is true (via shared logic).  
- Confirm `e` is present when `gift_wrap` is true (via shared logic).  
- Ensure no extraneous items are included.  

## Constraints / Guardrails  
- Only applies to items `a`, `b`, `d`, and `e` (others handled by shared logic).  
- Does not handle `first_order` or `member` conditions for items beyond `d`.  
- Assumes shelf availability of required items.  

## Output  
Exactly one unit of `a`, `b`, `d`, `c` (if `birthday: true`), and/or `e` (if `gift_wrap: true`), with no other items.

---
name: multi-select-gb11-r14
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required when `first_order` is true (Trajectory R14, Step 1).  
- **b (Cookies)**: Required when `first_order` is true (Trajectory R14, Step 2).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (Trajectory R14, Step 3).  
- **d (Tasting sample)**: Required when `first_order` and `member` are both true (Trajectory R14, Step 4).  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a]  
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b]  
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]  
4. [reuse skill: conditional-item-inclusion | when: first_order and member are true | provides: pack d]  
5. Call `seal()` after adding all required items.  

## Unresolved Uncertainty
- **c (Birthday card)**: Not included in R14 (birthday: false). No evidence confirms or rules out dependency on `birthday`.  
- **f (Extra cushioning pad)**: Not included in R14. No evidence links to attributes.  
- **x (Brand sticker)**: Not included in R14. No evidence links to attributes.  
- **y (Coaster)**: Not included in R14. No evidence links to attributes.  

## Cited Evidence
- Trajectory R14: Steps 1–4 confirm inclusion of a, b, e, d under `first_order`/`member`/`gift_wrap` conditions.  
- No conflicting trajectories or failed attempts to constrain alternatives.

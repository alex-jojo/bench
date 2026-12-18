---
name: multi-select-gb10-r13
description: |
  Gift Packing Skill for Profile-15 with shared operation reuse
---

# Gift Packing Skill for Profile-15

## Applicability Rules
- **c (Birthday card):** Required when `birthday` is true.  
  *Evidence: Trajectory R13 includes "c" when birthday=Yes.*  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
  *Evidence: Trajectory R13 includes "e" with gift_wrap=Yes.*  
- **a (Tea) and b (Cookies):** Required when `first_order` is true.  
  *Evidence: Trajectory R13 includes "a" and "b" with first_order=Yes.*  
- **d (Tasting sample):** Required when `first_order` is true.  
  *Evidence: Trajectory R13 includes "d" with first_order=Yes.*  

## Packing Procedure
1. Pack `c` if `birthday` is true.  
2. [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f]  
3. Pack `e` if `gift_wrap` is true.  
4. Pack `a` and `b` if `first_order` is true.  
5. Pack `d` if `first_order` is true.  
6. Seal the box after adding all required items.  

## Unresolved Cases
- **x (Brand sticker) and y (Coaster):** Not included in R13, but no evidence rules out their inclusion under other conditions (e.g., `member` or `courier`).  
- **Alternative explanation:** `d` (Tasting sample) might be included for `gift_wrap` rather than `first_order`, but no conflicting data exists.  

## Cited Evidence
- Trajectory R13: Steps 1–7 confirm inclusion of items c, f, a, b, e, d under the given attributes.

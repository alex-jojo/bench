---
name: multi-select-gb07-r10
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Untested. May depend on `courier` or `first_order`.  
- **x (Brand sticker)**: Untested. May depend on `member` or `first_order`.  
- **y (Coaster)**: Untested. May depend on `gift_wrap` or `courier`.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack `a`]
2. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack `b`]
3. [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: pack `c`]
4. [reuse skill: conditional-item-inclusion | when: `first_order` is true | provides: pack `d`]
5. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack `e`]
6. Reserve one call to seal.  
7. Seal only when the box contains exactly the required items (no extras).

## Unresolved Uncertainties
- **f**, **x**, **y** conditions: No observations in R10. May depend on `courier`, `member`, or other attributes.  

## Cited Evidence
- **R10**: Failed task with box `["a", "b", "e", "d"]`. Rewards for `a`, `b`, `e` (steps 1–3), 0 for `d` (step 4).  
- **No conflicting examples** to rule out rules for `a`, `b`, or `e`.

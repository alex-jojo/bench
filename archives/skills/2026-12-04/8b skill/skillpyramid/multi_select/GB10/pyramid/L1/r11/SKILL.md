---
name: multi-select-gb10-r11
description: |
  Gift Packing Skill with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **a (Tea)**, **b (Cookies)**, **e (Decorative ribbon)**, **x (Brand sticker)**, **y (Coaster)**: Determined by conditional-item-inclusion.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, `member`, `first_order`, `courier` are defined | provides: conditional item inclusion logic]  
2. Pack each item in the output list from step 1.  
3. Seal only when the box contains exactly the items returned by the conditional-item-inclusion skill (no extras, no omissions).  

## Unresolved Cases
- **e (Decorative ribbon)**: Handled by `gift_wrap` condition in conditional-item-inclusion.  
- **x (Brand sticker)** and **y (Coaster)**: Handled by `member` and `courier` conditions in conditional-item-inclusion.  
- **a (Tea)** and **b (Cookies)**: Handled by `gift_wrap` and `first_order` conditions in conditional-item-inclusion.  

## Cited Evidence
- **R11**: Task failure due to omission of `c` (birthday true), inclusion of `f` (courier true), and `d` (first_order true). These are now fully managed by the conditional-item-inclusion skill.

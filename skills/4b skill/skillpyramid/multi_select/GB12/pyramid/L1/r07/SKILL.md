---
name: multi-select-gb12-r07
description: |
  When to use multi-select-gb12-r07.
---

# Gift Packing Skill for Profile-04

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `first_order` is true and `gift_wrap` is false.  
- **e (Decorative ribbon)**: Not required in this profile.  
- **f (Extra cushioning pad)**: Not required in this profile.  
- **x (Brand sticker)**: Not required in this profile (untested possibility).  
- **y (Coaster)**: Not required in this profile (untested possibility).  

## Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: first_order=true and gift_wrap=false | provides: required items for Profile-04]  
2. Pack items as determined by the reused skill.  
3. [reuse skill: attribute-based-item-selection-and-sealing | when: birthday=true | provides: required items for birthday occasions]  
4. Pack items as determined by the reused skill.  
5. Seal the box only after all required items are packed (no extra items).  

## Unresolved Uncertainty
- **x (Brand sticker)**: Not required in this profile, but its inclusion could depend on `member` or `courier` attributes (untested).  
- **y (Coaster)**: No evidence for inclusion in this profile (untested).  
- **e (Decorative ribbon)** and **f (Extra cushioning pad)**: No evidence for inclusion in this profile (untested).  

## Key Constraints
- **Invalid Packing**: Packing `x` in this profile (R07) was rewarded 0, indicating it is unneeded.  
- **Sealing Rule**: Sealing must occur only when the box contains exactly the required items (no extras).

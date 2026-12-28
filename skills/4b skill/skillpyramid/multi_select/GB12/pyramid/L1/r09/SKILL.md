---
name: multi-select-gb12-r09
description: |
  When to use multi-select-gb12-r09.
---

# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required when `gift_wrap` is false and `courier` is true.  
- **b (Cookies)**: Required when `first_order` is false and `gift_wrap` is false.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **d (Tasting sample)**: Never required for standard orders.  
- **e (Decorative ribbon)**: Untested possibility; evidence rules out requirement for `courier` true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Never required for non-member orders.  
- **y (Coaster)**: Untested possibility; evidence rules out requirement for `gift_wrap` false.  

## Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: evaluating order attributes | provides: attribute-based item selection and sealing]  
2. **Seal** the box after confirming exactly one unit of each required item.  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: May be required for `courier` true, but no evidence confirms this in this profile.  
- **y (Coaster)**: May be required for `gift_wrap` true, but evidence rules it out here.  

## Evidence Cited
- **R09**: Sealed box with `a`, `b`, `f`, `y` failed due to unneeded item `y` (reward 0).  
- **R09**: `gift_wrap` is false, `courier` is true, and `birthday` is false.

---
name: multi-select-gb12-r05
description: |
  When to use multi-select-gb12-r05.
---

# Gift Packing Skill for Profile-06

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **e (Decorative ribbon)**: Never required (gift_wrap is false).  
- **f (Extra cushioning pad)**: Untested (not included in successful box).  
- **x (Brand sticker)**: Untested (not included in successful box).  
- **y (Coaster)**: Untested (not included in successful box).  

## Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: first_order is true | provides: required items based on attributes]  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **f, x, y**: Not included in the successful box, but their inclusion depends on untested conditions (e.g., member status, courier delivery).  
- **e**: Not included despite `member` being true, suggesting `gift_wrap` may override other attributes.  

## Evidence
- **R05**: Successful box contains `a`, `b`, `d` (first_order: true, gift_wrap: false).  
- **R05**: No reward for `c`, `e`, `f`, `x`, `y` (indicating they are unneeded under these conditions).

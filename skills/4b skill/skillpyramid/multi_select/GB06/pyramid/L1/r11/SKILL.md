---
name: multi-select-gb06-r11
description: |
  When to use multi-select-gb06-r11.
---

# Gift Packing Skill for Profile-18

## Applicability
- **a (Tea)**: Required if `first_order` is false (applies here)  
- **b (Cookies)**: Required if `member` is true (applies here)  
- **c (Birthday card)**: Never required (evidence: included in failed box when `birthday` is false)  
- **d (Tasting sample)**: Never required (no evidence of inclusion)  
- **e (Decorative ribbon)**: Required if `courier` is true (applies here)  
- **f (Extra cushioning pad)**: Required if `first_order` is false (applies here)  
- **x (Brand sticker)**: Unresolved (not packed in this attempt; could be required for `member` status)  
- **y (Coaster)**: Required if `courier` is true (applies here)  

## Packing and Sealing Procedure
1. [reuse skill: attribute-driven-packing | when: first_order, courier, gift_wrap, birthday, member | provides: packing items based on order attributes]
2. **Seal** only after confirming the box contains exactly one unit of each required item and no extras.  

## Unresolved Uncertainty
- **x (Brand sticker)**: Not packed in this attempt, but may be required for `member` status. Evidence is insufficient to confirm.  
- **d (Tasting sample)**: No evidence of inclusion or exclusion.  

## Key Constraints
- **c (Birthday card)** is explicitly excluded when `birthday` is false (evidence from failed box).  
- **x (Brand sticker)** and **d (Tasting sample)** remain untested possibilities due to limited data.

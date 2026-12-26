---
name: multi-select-gb10-r08
description: |
  Gift Packing Skill (Profile-22) with conditional item inclusion
---

# Gift Packing Skill (Profile-22)

## Applicability Rules
- **a (Tea)**: Required if `first_order` is true.  
  *Evidence*: Packed in R08 (first_order: true).  
- **b (Cookies)**: Required if `member` and `first_order` are both true.  
  *Evidence*: Packed in R08 (member: true, first_order: true).  
- **d (Tasting sample)**: Required if `first_order` is true.  
  *Evidence*: Packed in R08 (first_order: true).  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
  *Evidence*: Packed in R08 (courier: true).  
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false.  
  *Evidence*: Not packed in R08 (gift_wrap: false).  
- **c (Birthday card)**: Not required when `birthday` is false.  
  *Evidence*: Not packed in R08 (birthday: false).  
- **x (Brand sticker)**: Unresolved.  
  *Uncertainty*: No evidence in R08.  
- **y (Coaster)**: Unresolved.  
  *Uncertainty*: No evidence in R08.  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: conditional item selection]
2. Use the output from `conditional-item-inclusion` to determine required items.
3. Seal only after confirming all required items are included and no extras.  

## Unresolved Cases
- **x (Brand sticker)**: May depend on `member` or `first_order`, but no data in R08.  
- **y (Coaster)**: Could relate to `gift_wrap` or `courier`, but no evidence in R08.  
- **e (Ribbon)**: Required only if `gift_wrap` is true (ruled out in R08).

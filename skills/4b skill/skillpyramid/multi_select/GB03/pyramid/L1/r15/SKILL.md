---
name: multi-select-gb03-r15
description: |
  Gift Packing Skill for Profile-03 with reusable birthday card packing
---

# Gift Packing Skill for Profile-03

## Applicability
- **a (Tea)**: Always required  
- **b (Cookies)**: Always required  
- **c (Birthday card)**: Required when `birthday` is true  
- **d (Tasting sample)**: Always required  
- **e (Decorative ribbon)**: Never required  
- **f (Extra cushioning pad)**: Never required  
- **x (Brand sticker)**: Required when `member` is true  
- **y (Coaster)**: Never required  

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `d`, and `x` based on their always/conditional requirements.  
2. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c when birthday is true]  
3. **Seal** the box only after confirming it contains exactly one unit of each required item.  

## Unresolved Uncertainty
- **e (Ribbon)**: Not included in this profile, but no evidence rules it out.  
- **f (Cushioning pad)**: Not included, but no evidence confirms it is never required.  
- **y (Coaster)**: Not included, but no evidence confirms it is never required.  

## Evidence Cited
- **Trajectory R15**: Failed task due to missing `c` (Birthday card) despite packing `a`, `b`, `d`, and `x`. This confirms `c` is required when `birthday` is true.  
- **Order Attributes**: `birthday` = true, `member` = true, `gift_wrap` = false.

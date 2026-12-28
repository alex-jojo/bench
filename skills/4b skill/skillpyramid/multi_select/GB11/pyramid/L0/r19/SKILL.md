---
name: multi-select-gb11-r19
description: |
  Gift Packing Skill for Profile-14
---

```markdown
# Gift Packing Skill for Profile-14

## Applicability
- **a (Tea)**: Not required.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Not required when `birthday` is false.  
- **d (Tasting sample)**: Not required.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Not required.  
- **x (Brand sticker)**: Required when `member` is true.  
- **y (Coaster)**: Not required.  

## Packing and Sealing Procedure
1. **Pack** `b` (Cookies) if `gift_wrap` is true.  
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
3. **Pack** `x` (Brand sticker) if `member` is true.  
4. **Seal** the box only after all required items are packed once.  

## Unresolved Uncertainty
- **y (Coaster)**: Not explicitly required by any attribute, but included in this episode. No evidence rules it out.  
- **a (Tea)**: No attribute directly links it to packing. Could be optional or context-dependent.  

## Evidence Cited
- **R19**: Task failed due to missing `x` (Brand sticker) despite `member` being true. This confirms `x` is required for members.  
- **R19**: `b` and `e` were packed when `gift_wrap` was true, aligning with their inclusion.  
- **R19**: `c` was not packed despite `birthday` being false, confirming it is not required for non-birthday orders.  
```

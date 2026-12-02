---
name: multi-select-gb03-r15
description: |
  Gift Packing Skill for Profile-03
---

```markdown
# Gift Packing Skill for Profile-03

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `first_order` is false.  
- **d (Tasting sample)**: Required when `birthday` is true.  
- **x (Brand sticker)**: Required when `member` is true.  

**c (Birthday card)**: Not required in this case (birthday is true, but not packed).  
**e (Decorative ribbon)**: Not required.  
**f (Extra cushioning pad)**: Not required.  
**y (Coaster)**: Not required.  

## Packing and Sealing Procedure
1. **Pack** items based on the above rules.  
2. **Seal** only when the box contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **c (Birthday card)**: The evidence does not confirm whether it is required when `birthday` is true and `gift_wrap` is false. This remains untested.  
- **e (Decorative ribbon)**: No observed correlation with order attributes.  
- **y (Coaster)**: No observed correlation with order attributes.  

## Cited Evidence
- **R15**: The sealed box contained `a`, `b`, `d`, and `x` (rewarded steps), indicating these items are required. The absence of `c` (birthday card) despite `birthday` being true suggests it is not required in this profile.  
```

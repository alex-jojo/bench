---
name: multi-select-gb04-r18
description: |
  Gift Packing Skill for Profile-15
---

```markdown
# Gift Packing Skill for Profile-15

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Not required in this profile.  
- **x (Brand sticker)**: Not required in this profile.  
- **y (Coaster)**: Not required in this profile.  

## Packing and Sealing Procedure
1. **Pack items** based on the order attributes:  
   - If `birthday` is true, pack `c`.  
   - If `gift_wrap` is true, pack `b` and `e`.  
   - If `first_order` is true, pack `a` and `d`.  
2. **Seal** the box only after all required items are packed (no extras).  

## Unresolved Uncertainty
- **Item f (Extra cushioning pad)**: Not included in this profile, but could be required under other conditions (e.g., `member` true).  
- **Item y (Coaster)**: No evidence in this profile, but may depend on `courier` or other attributes.  
- **Item x (Brand sticker)**: No evidence in this profile, but may depend on `member` or `courier`.  

## Evidence
- **Trajectory R18** (successful):  
  - Packed `e`, `b`, `a`, `c`, `d` when `birthday`, `gift_wrap`, and `first_order` were true.  
  - Sealed box matched required items, confirming conditions for `c`, `e`, `b`, `a`, and `d`.  
```

---
name: multi-select-gb12-r03
description: |
  Gift Packing Skill for Profile-20
---

```markdown
# Gift Packing Skill for Profile-20

## Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Required if `courier` is true.  
- **e (Decorative ribbon)**: Required if `courier` is true.  
- **f (Extra cushioning pad)**: Not required (packed in R03 but extra).  
- **x (Brand sticker)**: Never required (no attribute links).  
- **y (Coaster)**: Never required (no attribute links).  

## Packing & Sealing Procedure
1. **Pack** `a`, `b`, `d`, and `e` based on `first_order` (true) and `courier` (true).  
2. **Do not pack** `c`, `f`, `x`, or `y` as they are unneeded.  
3. **Seal** only after the box contains exactly one unit of each required item (`a`, `b`, `d`, `e`).  

## Unresolved Uncertainty
- **f (Extra cushioning pad)**: Packed in R03 but not required. No evidence confirms its inclusion in other profiles.  
- **x (Brand sticker)** and **y (Coaster)**: No attributes link them to required conditions.  

## Evidence
- **R03**: Sealed box with `e`, `b`, `f`, `a`, `d` (task_success: false) due to extra `f`.  
- **R03**: `c`, `x`, `y` not packed, aligning with `birthday` (false) and no attribute for `x/y`.  
```

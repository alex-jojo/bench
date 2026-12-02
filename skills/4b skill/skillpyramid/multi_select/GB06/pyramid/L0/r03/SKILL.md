---
name: multi-select-gb06-r03
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability Rules
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `first_order` is true.  
- **e (Decorative ribbon)**: Required if `courier` is true.  
- **x (Brand sticker)**: Required if `member` is true.  
- **f (Extra cushioning pad)**: Not required (no applicable rule).  
- **y (Coaster)**: Not required (no applicable rule).  

## Packing and Sealing Procedure
1. **Pack items** based on the above rules.  
2. **Seal** the box only when it contains exactly one unit of every required item and no others.  

## Unresolved Uncertainty
- **f (Extra cushioning pad)** and **y (Coaster)** may be required in other profiles but are not required in this case.  
- The inclusion of **e (Ribbon)** depends on `courier` being true, which aligns with the example's conditions.  
- The **birthday card (c)** is definitively required when `birthday` is true, as demonstrated by the failed attempt in R03 (missing `c` led to `task_success`: false).  

## Evidence
- **R03**: The sealed box lacked `c` (Birthday card) despite `birthday` being true, confirming `c` is required.  
- **R03**: `x` (Brand sticker) and `e` (Ribbon) were packed, aligning with `member` and `courier` being true.  
- **R03**: `a`, `b`, and `d` were packed, matching `first_order` being true.  
```

---
name: multi-select-gb11-r18
description: |
  Gift Packing Skill for Profile-17
---

```markdown
# Gift Packing Skill for Profile-17

## Applicability
- **a (Tea)**: Never required.  
- **b (Cookies)**: Never required.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required if `courier` is true.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `f` (Extra cushioning pad) if `courier` is true.  
3. **Pack** `e` (Decorative ribbon) if `courier` is true.  
4. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: The inclusion in the final box is uncertain. The episode shows a failed task with a box containing `c`, `f`, and `a` (Tea), but the correct box may require `e` for courier delivery. This remains untested due to limited data.  
- **a (Tea)**: The inclusion in the episode is unverified. It may be an error or an untested possibility.  
```

---
name: multi-select-gb02-r16
description: |
  Gift Packing Skill for Profile-30
---

```markdown
# Gift Packing Skill for Profile-30

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Never required (no attribute links).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
- **x (Brand sticker)**: Required when `member` is true.  
- **y (Coaster)**: Required when `courier` is true.  

## Packing and Sealing Procedure
1. **Pack** items based on order attributes:
   - If `gift_wrap` is true, pack `e` and `f`.
   - If `first_order` is true, pack `a` and `b`.
   - If `member` is true, pack `x`.
   - If `courier` is true, pack `y`.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **x (Brand sticker)**: In R16, `member` is true but `x` was not packed. The evidence rules out `x` being unnecessary in this case, but the failed task suggests an untested possibility that `x` might be required only under additional conditions (e.g., `first_order` and `member` together).  
- **y (Coaster)**: In R16, `courier` is true but `y` was not packed. The evidence rules out `y` being unnecessary here, but the failed task indicates an untested possibility that `y` might be required only when `courier` and `gift_wrap` are both true.  
```

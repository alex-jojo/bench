---
name: multi-select-gb04-r19
description: |
  Gift Packing Skill for Profile-14
---

```markdown
# Gift Packing Skill for Profile-14

## Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Required if `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Never required (no attribute links).  
- **x (Brand sticker)**: Required if `member` is true.  
- **y (Coaster)**: Required if `first_order` is true.  

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:  
   - `first_order` → pack `a`, `b`, `y`.  
   - `gift_wrap` → pack `d`, `e`.  
   - `member` → pack `x`.  
2. **Seal** only after the box contains exactly one unit of each required item (no extras).  

## Unresolved Uncertainty
- **f (Extra cushioning pad)**: No evidence links it to any attribute. May be required in other profiles but not in this case.  
- **c (Birthday card)**: Confirmed not required here, but could be needed in profiles with `birthday` true.  
```

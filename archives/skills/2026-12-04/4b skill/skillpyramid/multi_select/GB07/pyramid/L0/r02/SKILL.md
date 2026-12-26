---
name: multi-select-gb07-r02
description: |
  Gift Packing Skill for Profile-11
---

```markdown
# Gift Packing Skill for Profile-11

## Applicability
- **a (Tea)**: Required if `birthday` is true and `gift_wrap` is true.  
- **b (Cookies)**: Required if `birthday` is true and `gift_wrap` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Untested; not included in successful boxes.  
- **x (Brand sticker)**: Untested; not included in successful boxes.  
- **y (Coaster)**: Untested; not included in successful boxes.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `c`, `d`, and `e` if the order has `birthday: true` and `gift_wrap: true`.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **f, x, y**: No evidence confirms they are never required. Their inclusion depends on untested conditions (e.g., `member`, `first_order`, or `courier`).  
- **a, b**: May be required under other attribute combinations not tested in this trajectory.  
```

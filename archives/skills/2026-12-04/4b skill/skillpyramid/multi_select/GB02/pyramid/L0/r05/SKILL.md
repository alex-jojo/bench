---
name: multi-select-gb02-r05
description: |
  Gift Packing Skill for Profile-16
---

```markdown
# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required when `first_order` is false.  
- **b (Cookies)**: Required when `first_order` is false.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **c (Birthday card)**: Not required when `birthday` is false.  
- **d (Tasting sample)**: Not required when `gift_wrap` is false.  
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false.  
- **x (Brand sticker)**: Not required when `member` is false.  
- **y (Coaster)**: Not required when `first_order` is false.  

## Packing and Sealing Procedure
1. **Pack** items based on the above conditions.  
2. **Seal** the box only when it contains exactly one unit of every required item (a, b, f) and no others.  

## Unresolved Uncertainty
- The inclusion of **a** and **b** may also depend on `courier` being true, but this is not confirmed by the provided trajectory.  
- The role of `gift_wrap` and `member` in determining other items (e.g., `x`) remains untested and requires further evidence.  
```

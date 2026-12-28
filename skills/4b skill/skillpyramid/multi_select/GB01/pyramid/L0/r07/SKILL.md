---
name: multi-select-gb01-r07
description: |
  Gift Packing Skill for Profile-28
---

```markdown
# Gift Packing Skill for Profile-28

## Applicability
- **a (Tea)**: Required when `gift_wrap` and `first_order` are true.  
- **b (Cookies)**: Required when `gift_wrap` and `first_order` are true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Not required when `birthday` is false.  
- **d (Tasting sample)**: Not required (no applicable attributes).  
- **x (Brand sticker)**: Not required (no applicable attributes).  
- **y (Coaster)**: Not required (no applicable attributes).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `e`, and `f` based on the order attributes.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- The inclusion of `d`, `x`, and `y` depends on untested scenarios.  
- The requirement for `c` when `birthday` is false is not definitively ruled out in other profiles.  
- The role of `member` or `courier` in item selection remains unexplored.  
```

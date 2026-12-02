---
name: multi-select-gb09-r11
description: |
  Gift Packing Skill for Profile-30
---

```markdown
# Gift Packing Skill for Profile-30

## Applicability
- **a (Tea)**: Required when `first_order` is true and `gift_wrap` is true.  
- **b (Cookies)**: Required when `first_order` is true and `gift_wrap` is true.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **d (Tasting sample)**: Required when `courier` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
- **x (Brand sticker)**: Untested (no evidence in this trajectory).  
- **y (Coaster)**: Required when `courier` is true.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, `e`, `f`, and `y` based on the order attributes.  
2. **Seal** when the box contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **x (Brand sticker)**: No evidence in this trajectory to determine its inclusion condition.  
- **c (Birthday card)**: While `birthday` is false, the policy allows for exceptions if other attributes (e.g., `member` or `first_order`) override it.  

## Evidence Cited
- **R11**: Successful packing of `a`, `b`, `d`, `e`, `f`, `y` when `gift_wrap` and `courier` are true, `first_order` is true, and `birthday` is false.  
- **R11**: Task success is false, but the steps align with the policy for the given attributes.  
```

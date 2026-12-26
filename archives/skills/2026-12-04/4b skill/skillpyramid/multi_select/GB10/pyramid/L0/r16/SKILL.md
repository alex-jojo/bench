---
name: multi-select-gb10-r16
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Untested possibility; not required by any attribute.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `courier` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Required when `member` is true.  
- **y (Coaster)**: Required when `first_order` is true.  

## Packing and Sealing Procedure
1. **Pack** items based on order attributes:  
   - Include `c` if `birthday` is true.  
   - Include `x` if `member` is true.  
   - Include `a` and `y` if `first_order` is true.  
   - Include `d` and `f` if `courier` is true.  
   - Include `e` if `gift_wrap` is true.  
2. **Seal** only when the box contains exactly one unit of every required item and no others.  

## Unresolved Uncertainty
- **b (Cookies)**: Included in a successful attempt but not required by any attribute. This may be an untested possibility or an exception.  
- **e (Decorative ribbon)**: Not included in this profile due to `gift_wrap` being false, but its inclusion depends on the `gift_wrap` attribute.  
```

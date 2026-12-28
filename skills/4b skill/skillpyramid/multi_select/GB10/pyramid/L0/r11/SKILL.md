---
name: multi-select-gb10-r11
description: |
  Gift Packing Skill for Profile-21
---

```markdown
# Gift Packing Skill for Profile-21

## Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `courier` is true.  
- **e (Decorative ribbon)**: Required if `courier` is true.  
- **f (Extra cushioning pad)**: Required if `first_order` is true.  
- **x (Brand sticker)**: Required if `first_order` is true.  
- **y (Coaster)**: Required if `courier` is true.  

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:  
   - If `birthday` is true, pack **c**.  
   - If `courier` is true, pack **d**, **e**, **y**.  
   - If `first_order` is true, pack **a**, **b**, **f**, **x**.  
2. **Seal** the box only when it contains exactly one unit of each required item (no extras, no missing items).  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: The trajectory does not confirm if `courier` is the sole condition for its inclusion. A future episode with `courier` false and `e` absent could clarify this.  
- **x (Brand sticker)**: The trajectory does not confirm if `first_order` is the sole condition. A future episode with `first_order` false and `x` absent could resolve this.  
```

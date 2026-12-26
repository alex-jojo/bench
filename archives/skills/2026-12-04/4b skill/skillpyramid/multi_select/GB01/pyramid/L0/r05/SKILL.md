---
name: multi-select-gb01-r05
description: |
  Gift Packing Skill for Profile-29
---

```markdown
# Gift Packing Skill for Profile-29

## Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `gift_wrap` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true.  
- **x (Brand sticker)**: Required if `first_order` or `courier` is true.  
- **y (Coaster)**: Required if `courier` is true.  

## Packing and Sealing Procedure
1. **Pack** items based on the above conditions.  
2. **Seal** the box only when it contains exactly one unit of every required item (as determined by the order attributes) and no other items.  

## Unresolved Uncertainty
- **y (Coaster)**: While the recorded attempt failed due to missing `y` (courier: true), the policy does not explicitly state that `courier` necessitates `y`. This remains untested.  
- **x (Brand sticker)**: The inclusion of `x` is tied to `first_order` or `courier`, but no explicit rule links `x` to `courier` in the training data.  
```

---
name: multi-select-gb02-r18
description: |
  Gift Packing Skill for Profile-17
---

```markdown
# Gift Packing Skill for Profile-17

## Applicability
- **a (Tea)**: Required when `courier` is true.  
- **b (Cookies)**: Required when `first_order` is false.  
- **c (Birthday card)**: Required when `gift_wrap` is true.  
- **d (Tasting sample)**: Not determined by this trajectory.  
- **e (Decorative ribbon)**: Not determined by this trajectory.  
- **f (Extra cushioning pad)**: Required when `birthday` is true.  
- **x (Brand sticker)**: Not determined by this trajectory.  
- **y (Coaster)**: Not determined by this trajectory.  

## Packing and Sealing Procedure
1. **Pack** `a` if `courier` is true.  
2. **Pack** `b` if `first_order` is false.  
3. **Pack** `f` if `birthday` is true.  
4. **Pack** `c` if `gift_wrap` is true.  
5. **Seal** the box only when it contains exactly one unit of each required item (as determined by the above rules) and no others.  

## Unresolved Uncertainty
- The inclusion of `d`, `e`, `x`, and `y` is not constrained by this trajectory. Alternative explanations may involve other attributes (e.g., `member`, `first_order`) or untested conditions.  
- The requirement for `c` (Birthday card) is untested in cases where `gift_wrap` is true and `birthday` is true but `gift_wrap` is false.  

## Evidence Constraints
- **c** is ruled out when `gift_wrap` is false (e.g., in this trajectory).  
- **f** is required when `birthday` is true (e.g., in this trajectory).  
- **a** and **b** are required when `courier` and `first_order` are true/false, respectively.  
```

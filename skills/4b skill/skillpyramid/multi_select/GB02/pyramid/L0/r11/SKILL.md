---
name: multi-select-gb02-r11
description: |
  Gift Packing Skill for Profile-15
---

```markdown
# Gift Packing Skill for Profile-15

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Unresolved; no evidence in this trajectory.  
- **x (Brand sticker)**: Unresolved; no evidence in this trajectory.  
- **y (Coaster)**: Unresolved; no evidence in this trajectory.  

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:  
   - If `birthday` is true, pack **c**.  
   - If `gift_wrap` is true, pack **d** and **e**.  
   - If `first_order` is true, pack **a** and **b**.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **f, x, y**: No evidence in this trajectory to determine their inclusion conditions.  
- **Brand sticker (x)**: Not included in this case despite `member` being true, but this does not rule out its inclusion under other conditions.  
- **Coaster (y)**: Not included in this case despite `courier` being false, but this does not rule out its inclusion under other conditions.  

## Notes
- The policy is fixed, but this skill is based on a single trajectory (R11).  
- Unresolved cases (f, x, y) require further evidence from additional trajectories.  
- The successful box in R11 contains **d, a, c, b, e** and is sealed correctly.  
```

---
name: multi-select-gb01-r11
description: |
  Gift Packing Skill for Profile-22
---

```markdown
# Gift Packing Skill for Profile-22

## Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Required if `courier` is true.  
- **e (Decorative ribbon)**: Never required (gift_wrap is false).  
- **f (Extra cushioning pad)**: Required if `courier` is true or `first_order` is true.  
- **x (Brand sticker)**: Untested possibility (packed but unneeded in this case).  
- **y (Coaster)**: Unresolved uncertainty (no evidence in this trajectory).  

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `d`, and `f` based on `first_order` and `courier` attributes.  
2. **Do not pack** `x` (unneeded in this profile).  
3. **Seal** only after confirming the box contains exactly the required items.  

## Unresolved Uncertainty
- **y (Coaster)**: No evidence in this trajectory to determine its inclusion condition.  
- **x (Brand sticker)**: May be required in other profiles but untested here.  

## Evidence Cited
- **Trajectory R11**: Failed task_success due to inclusion of `x` (unneeded item).  
- **Rewards**: First packs of `a`, `b`, `f`, and `d` earned points; `x` packed but unneeded.  
- **Policy**: Items must match exactly the required conditions; extra items (like `x`) cause failure.  
```

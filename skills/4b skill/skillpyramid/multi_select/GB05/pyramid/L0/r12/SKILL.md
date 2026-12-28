---
name: multi-select-gb05-r12
description: |
  Gift Packing Skill for Profile-03
---

```markdown
# Gift Packing Skill for Profile-03

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Not required under current conditions.  
- **e (Decorative ribbon)**: Required when `birthday` is true.  
- **f (Extra cushioning pad)**: Not required under current conditions.  
- **x (Brand sticker)**: Not required under current conditions.  
- **y (Coaster)**: Not required under current conditions.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `c`, and `e` based on the order attributes:  
   - `c` is required if `birthday` is true.  
   - `a` and `b` are required if `member` is true.  
   - `e` is required if `birthday` is true.  
2. **Seal** the box only after all required items are packed, ensuring no extra items are added.  

## Unresolved Uncertainty
- The inclusion of `e` (Decorative ribbon) is not definitively tied to `birthday` or `member` attributes in this trajectory.  
- The absence of `x` (Brand sticker) and `y` (Coaster) in the successful box does not rule out their inclusion under different conditions (e.g., `gift_wrap` true).  
- The policy may require additional items based on unobserved attributes (e.g., `first_order` or `courier`).  

## Evidence
- **R12**: Successful box includes `c`, `a`, `b`, `e` when `birthday` is true and `member` is true.  
- **R12**: No evidence of `x`, `y`, or `d` being required in this profile.  
```

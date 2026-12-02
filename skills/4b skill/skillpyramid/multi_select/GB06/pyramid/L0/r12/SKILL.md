---
name: multi-select-gb06-r12
description: |
  Gift Packing Skill: Profile-24
---

```markdown
# Gift Packing Skill: Profile-24

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true and `courier` is true.  
- **b (Cookies)**: Required when `gift_wrap` is true and `courier` is true.  
- **c (Birthday card)**: Never required (birthday is false in this profile).  
- **d (Tasting sample)**: Never required (no attribute links).  
- **e (Decorative ribbon)**: Untested possibility (not included in this profile's box).  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true and `courier` is true.  
- **x (Brand sticker)**: Untested possibility (not included in this profile's box).  
- **y (Coaster)**: Untested possibility (not included in this profile's box).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` when `gift_wrap` and `courier` are true.  
2. **Seal** only after confirming the box contains exactly one unit of each required item.  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: Not included in this profile's box, but may be required in other profiles.  
- **x (Brand sticker)** and **y (Coaster)**: Not included in this profile's box, but may be required in other profiles.  

## Evidence
- **Trajectory R12**: `gift_wrap` and `courier` true → packed `a`, `b`, `f` (task_success: false, indicating missing items).  
- **Unresolved**: Other items (e, x, y) not tested in this profile.  
```

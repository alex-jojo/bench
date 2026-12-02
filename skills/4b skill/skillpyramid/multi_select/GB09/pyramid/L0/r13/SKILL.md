---
name: multi-select-gb09-r13
description: |
  Gift Packing Skill for Profile-03
---

```markdown
# Gift Packing Skill for Profile-03

## Applicability
- **a (Tea)**: Required when `birthday` is true and `gift_wrap` is false.  
- **b (Cookies)**: Required when `birthday` is true and `gift_wrap` is false.  
- **d (Tasting sample)**: Required when `birthday` is true and `gift_wrap` is false.  
- **c (Birthday card)**: Unresolved. Not included in the successful box (R13), but not ruled out by evidence.  
- **e (Decorative ribbon)**: Not required in this profile.  
- **f (Extra cushioning pad)**: Not required in this profile.  
- **x (Brand sticker)**: Not required in this profile.  
- **y (Coaster)**: Not required in this profile.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` when `birthday` is true and `gift_wrap` is false.  
2. **Seal** the box once all required items are packed (no extras).  

## Unresolved Uncertainty
- The inclusion of **c (Birthday card)** is not determined by this trajectory. It may be required in other scenarios (e.g., when `gift_wrap` is true) but is not confirmed here.  
- The policy for items **e, f, x, y** remains untested in this profile.  

## Evidence
- **Trajectory R13**: Successful box contains `a`, `b`, `d` with `birthday: true`, `gift_wrap: false`.  
- **Trajectory R13**: No reward for `c`, `e`, `f`, `x`, or `y`, indicating they are unneeded in this profile.  
```

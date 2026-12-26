---
name: multi-select-gb12-r18
description: |
  Provisional Skill: Gift Packing for Profile-23
---

```markdown
# Provisional Skill: Gift Packing for Profile-23

## Applicability
- **a (Tea)**: Required when `first_order` is true and `member` is true.  
- **b (Cookies)**: Required when `first_order` is true and `member` is true.  
- **d (Tasting sample)**: Required when `courier` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **c (Birthday card)**: Not required in this profile (gift_wrap is false).  
- **e (Decorative ribbon)**: Not required in this profile (gift_wrap is false).  
- **x (Brand sticker)**: Not required in this profile.  
- **y (Coaster)**: Not required in this profile.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `f` based on the profile attributes.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **c (Birthday card)**: May be required in profiles with `gift_wrap` true or `birthday` true and `member` false.  
- **e (Decorative ribbon)**: May be required if `gift_wrap` is true or `courier` is false.  
- **x (Brand sticker)** and **y (Coaster)**: No clear inclusion rules in this profile.  

## Cited Evidence
- **Trajectory R18 (Step 1–5)**: Successfully packed `a`, `b`, `d`, `f` and sealed the box under `birthday: true`, `member: true`, `first_order: true`, `gift_wrap: false`, `courier: true`.  
- **Untested Possibility**: `c` might be required in other profiles (e.g., `gift_wrap: true`).  
- **Evidence Rules Out**: `c`, `e`, `x`, `y` are not required in this profile due to `gift_wrap: false` and other attributes.  
```

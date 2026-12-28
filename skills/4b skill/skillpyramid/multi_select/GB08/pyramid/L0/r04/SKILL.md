---
name: multi-select-gb08-r04
description: |
  Gift Packing Skill for Profile-18
---

```markdown
# Gift Packing Skill for Profile-18

## Applicability
- **a (Tea)**: Required if `member` is true.  
- **b (Cookies)**: Required if `member` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `courier` is true.  
- **e (Decorative ribbon)**: Never required.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `f` if their respective conditions are met (member, courier, or birthday).  
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: No evidence confirms or rules out its inclusion in other profiles.  
- **x (Brand sticker)** and **y (Coaster)**: No recorded instances show their inclusion, but no explicit policy excludes them.  
- **c (Birthday card)**: Excluded in this profile due to `birthday: false`, but its inclusion depends on the `birthday` attribute, which is explicitly tied to the occasion.  

## Evidence Cited
- **R04**: Successful sealing of `d`, `a`, `f`, `b` when `member: true` and `courier: true`.  
- **R04**: `c`, `e`, `x`, `y` not included, confirming they are never required in this profile.  
```

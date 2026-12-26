---
name: multi-select-gb09-r12
description: |
  Gift Packing Skill: Member-Related Items
---

```markdown
# Gift Packing Skill: Member-Related Items

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **d (Tasting sample)**: Required when `member` is true.  
- **x (Brand sticker)**: Required when `member` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **e (Decorative ribbon)**: Unresolved (not packed in this profile).  
- **f (Extra cushioning pad)**: Never required (no evidence).  
- **y (Coaster)**: Unresolved (not packed in this profile).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `x` when `member` is true.  
2. **Seal** only after confirming the box contains exactly one unit of each required item.  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: Not packed in this profile, but may be required in other scenarios.  
- **y (Coaster)**: Not packed in this profile, but may be required in other scenarios.  

## Evidence
- **Trajectory R12**: Failed sealing after packing `x`, `d`, `b`, and `a` (member: true). The task success was false, suggesting these items may not be sufficient or the correct combination is different.  
- **Constraints**: No evidence rules out `e` or `y` in this profile, but they were not included in the successful box.  
```

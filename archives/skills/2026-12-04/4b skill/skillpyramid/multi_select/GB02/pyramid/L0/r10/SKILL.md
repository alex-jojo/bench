---
name: multi-select-gb02-r10
description: |
  Gift Packing Skill for Profile-21
---

```markdown
# Gift Packing Skill for Profile-21

## Applicability
- **a (Tea)**: Never required.  
- **b (Cookies)**: Never required.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Never required.  
- **f (Extra cushioning pad)**: Required when `first_order` is true.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Required when `courier` is true.  

## Packing and Sealing Procedure
1. **Pack items** based on the order attributes:  
   - If `birthday` is true, pack `c`.  
   - If `first_order` is true, pack `f`.  
   - If `courier` is true, pack `y`.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **Item `e` (Decorative ribbon)**: Not required in this profile, but no evidence rules it out.  
- **Item `a` (Tea)**: Packed in the example but not required, suggesting it may be optional in some cases.  

## Evidence Cited
- **Trajectory R10**: The sealed box lacked `c` (birthday card) despite `birthday` being true, leading to `task_success` false. This confirms `c` is required.  
- **Trajectory R10**: `f` (Extra cushioning pad) was packed when `first_order` was true, aligning with its requirement.  
- **Trajectory R10**: `y` (Coaster) was packed when `courier` was true, aligning with its requirement.  
```

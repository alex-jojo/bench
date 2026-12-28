---
name: multi-select-gb09-r06
description: |
  Provisional Skill: Gift Box Packing Rules
---

```markdown
# Provisional Skill: Gift Box Packing Rules

## Applicability
- **c**: Required when `birthday` is true.  
- **a**: Required when `member` is true or `first_order` is true.  
- **b**: Required when `gift_wrap` is false.  
- **d**: Required when `courier` is true.  
- **e**: Not required in this profile.  
- **f**: Not required in this profile.  
- **x**: Not required in this profile.  
- **y**: Not required in this profile.  

## Packing and Sealing Procedure
1. **Pack** items based on order attributes:  
   - If `birthday` is true, **pack `c`**.  
   - If `member` is true or `first_order` is true, **pack `a`**.  
   - If `gift_wrap` is false, **pack `b`**.  
   - If `courier` is true, **pack `d`**.  
2. **Seal** only after confirming the box contains exactly one unit of each required item and no extras.  

## Unresolved Uncertainty
- **e, f, x, y**: No evidence in this trajectory confirms their inclusion or exclusion.  
- **a, b, d**: Conditions may vary based on interactions not captured in this single example.  

## Evidence Cited
- **Trajectory R06**: Failed due to missing `c` (birthday card) despite packing `a`, `b`, and `d`. This confirms `c` is required when `birthday` is true.  
- **Other items**: No constraints from this trajectory to determine their inclusion.  
```

---
name: multi-select-gb06-r04
description: |
  Gift Packing Skill for Profile-25
---

```markdown
# Gift Packing Skill for Profile-25

## Applicability
- **a (Tea)**: Required when `birthday` is true and `gift_wrap` is true.  
- **b (Cookies)**: Required when `birthday` is true and `gift_wrap` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Unresolved; no evidence in this trajectory.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Unresolved; no evidence in this trajectory.  
- **x (Brand sticker)**: Unresolved; no evidence in this trajectory.  
- **y (Coaster)**: Unresolved; no evidence in this trajectory.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `c`, and `e` if `birthday` is true and `gift_wrap` is true.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item.  

## Unresolved Uncertainty
- **d**, **f**, **x**, and **y** are not definitively required based on this trajectory.  
- The failure of `task_success` in this episode (R04) suggests potential missing requirements, but no additional evidence is available to confirm or rule out these items.  
- The inclusion of `e` (decorative ribbon) is supported by `gift_wrap` being true, but this remains untested for other scenarios.  

## Cited Evidence
- **R04**: Pack `e`, `a`, `c`, `b` when `birthday` = true, `gift_wrap` = true. Task success is false, indicating potential missing requirements or system inconsistencies.  
```

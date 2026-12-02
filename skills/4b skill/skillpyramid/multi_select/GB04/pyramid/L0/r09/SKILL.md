---
name: multi-select-gb04-r09
description: |
  Skill: Gift Packing for Order Profile 28
---

```markdown
# Skill: Gift Packing for Order Profile 28

## Applicability
- **a (Tea)**: Required when `first_order` is true and `gift_wrap` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Required when `gift_wrap` is true.  
- **e (Decorative ribbon)**: Unresolved (not present in sealed box, but not ruled out).  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Unresolved (not present in sealed box, but not ruled out).  
- **y (Coaster)**: Unresolved (not present in sealed box, but not ruled out).  

## Packing and Sealing Procedure
1. **Pack** items based on the following rules:
   - Pack **a** if `first_order` is true.
   - Pack **b** if `first_order` is true.
   - Pack **d** if `gift_wrap` is true.
   - Pack **f** if `courier` is true.
2. **Seal** only after confirming the box contains exactly one unit of each required item and no others.

## Unresolved Uncertainties
- **e (Decorative ribbon)**: Not included in the sealed box (R09), but its inclusion is not ruled out by the observed conditions.  
- **x (Brand sticker)**: Not included in the sealed box (R09), but its inclusion is not ruled out.  
- **y (Coaster)**: Not included in the sealed box (R09), but its inclusion is not ruled out.  

## Evidence
- **R09**: Sealed box contained `a`, `b`, `d`, `f` (task_success: false).  
  - `gift_wrap` and `courier` were true, but `e`, `x`, and `y` were absent.  
  - `first_order` was true, but `c` (birthday card) was not included.  
```

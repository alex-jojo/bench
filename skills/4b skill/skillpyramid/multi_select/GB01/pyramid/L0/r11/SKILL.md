---
name: multi-select-gb01-r11
description: |
  Provisional Skill: Gift Box Packing for Order Profile (birthday: false, member: true, first_order: true, gift_wrap: false, courier: true)
---

```markdown
# Provisional Skill: Gift Box Packing for Order Profile (birthday: false, member: true, first_order: true, gift_wrap: false, courier: true)

## Applicability
- **a (Tea)**: Always required.  
- **b (Cookies)**: Always required.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Always required (courier delivery implies perishable items).  
- **e (Decorative ribbon)**: Untested (no evidence in this profile).  
- **f (Extra cushioning pad)**: Always required (first_order + member status).  
- **x (Brand sticker)**: Always required (member status).  
- **y (Coaster)**: Untested (no evidence in this profile).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, `f`, and `x` in any order.  
2. **Seal** the box only after confirming exactly one unit of each required item is present.  

## Unresolved Uncertainty
- **e (Decorative ribbon)** and **y (Coaster)** may be required in other profiles but are untested here.  
- The task_success failure in this episode suggests the sealed box may have missed a required item (e.g., `e` or `y`), but the evidence does not confirm this.  

## Evidence Cited
- **R11**: Pack `b`, `a`, `x`, `f`, `d` (5 items) and seal, resulting in task_success: false.  
- **Policy**: Items are required based on order attributes (e.g., `f` for first_order + member, `d` for courier).  
```

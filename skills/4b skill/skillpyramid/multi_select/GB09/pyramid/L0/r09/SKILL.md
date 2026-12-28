---
name: multi-select-gb09-r09
description: |
  Provisional Skill: Gift Box Packing for Courier Delivery (No Birthday, No Membership, No First Order, No Gift Wrap)
---

```markdown
# Provisional Skill: Gift Box Packing for Courier Delivery (No Birthday, No Membership, No First Order, No Gift Wrap)

## Applicability
- **a (Tea)**: Required when courier delivery is true (courier: true) and no birthday card is needed (birthday: false).  
- **b (Cookies)**: Required when courier delivery is true (courier: true) and no gift wrap is requested (gift_wrap: false).  
- **e (Decorative ribbon)**: Required when courier delivery is true (courier: true) and no birthday card is needed (birthday: false).  
- **f (Extra cushioning pad)**: Required when courier delivery is true (courier: true) and no gift wrap is requested (gift_wrap: false).  

**c (Birthday card)**: Excluded (birthday: false).  
**d (Tasting sample)**: Unresolved (no attribute rules apply).  
**x (Brand sticker)**: Unresolved (no attribute rules apply).  
**y (Coaster)**: Unresolved (no attribute rules apply).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `e`, and `f` if courier delivery is true and no birthday card is needed.  
2. **Seal** the box once all required items are packed (no extra items).  

## Unresolved Uncertainty
- **d**, **x**, and **y** may be required under untested conditions (e.g., courier delivery + gift wrap, or member status).  
- The task_success flag in the recorded attempt (false) suggests the sealed box may have been incomplete, but the packed items (`e`, `a`, `f`, `b`) align with the policy for the given attributes.  
```

---
name: multi-select-gb02-r12
description: |
  Skill: Pack and Seal Gift Box for First Order with Courier Delivery
---

```markdown
### Skill: Pack and Seal Gift Box for First Order with Courier Delivery

#### Applicability
- **a (Tea)**: Required if `first_order` is true and `courier` is true.  
- **b (Cookies)**: Required if `first_order` is true and `courier` is true.  
- **f (Extra cushioning pad)**: Required if `first_order` is true and `courier` is true.  
- **y (Coaster)**: Required if `courier` is true.  
- **c (Birthday card)**: Not required (birthday is false).  
- **d (Tasting sample)**: Not required (no evidence links to attributes).  
- **e (Decorative ribbon)**: Untested possibility (could be required if `gift_wrap` were true, but it is false).  
- **x (Brand sticker)**: Untested possibility (could be required for courier, but not confirmed).  

#### Packing and Sealing Procedure
1. **Pack** `a`, `b`, `f`, and `y` if `first_order` is true and `courier` is true.  
2. **Seal** only after all required items are packed once.  

#### Unresolved Uncertainty
- **e (Decorative ribbon)**: May be required if `gift_wrap` were true, but `gift_wrap` is false in this case.  
- **x (Brand sticker)**: No evidence links it to the attributes in this profile.  

#### Evidence Cited
- **Trajectory R12**: Sealed box contained `y`, `f`, `a`, `b` (4 items), but `task_success` was false. This suggests the correct box may require additional items (e.g., `e` or `x`) not packed in this attempt.  
- **Attributes**: `first_order` = true, `courier` = true, `gift_wrap` = false.  

#### Note
This skill is based on the single recorded attempt. Other possibilities (e.g., `e` or `x`) remain untested and cannot be ruled out without additional data.  
```

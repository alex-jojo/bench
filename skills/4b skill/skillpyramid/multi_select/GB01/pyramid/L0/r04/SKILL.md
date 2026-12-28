---
name: multi-select-gb01-r04
description: |
  Gift Packing Skill for Profile-11
---

```markdown
# Gift Packing Skill for Profile-11

## Applicability
- **a (Tea)**: Never required.  
- **b (Cookies)**: Never required.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Never required.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
3. **Seal** the box only after exactly one unit of each required item is packed.  

## Unresolved Uncertainty
- **Item `a` (Tea)**: Not required in this profile, but the trajectory includes it in a failed attempt.  
- **Item `b` (Cookies)**: Not required, but included in the failed attempt.  

## Evidence
- **R04**: Sealed box contained `c`, `a`, `b` (incorrect). `e` was missing, leading to `task_success: false`.  
- **Policy**: `gift_wrap: true` requires `e`; `birthday: true` requires `c`.  
- **Constraints**: Unpacked items (`a`, `b`) are untested possibilities; `e` is explicitly required for `gift_wrap`.  

## Note
This skill assumes `e` is required for `gift_wrap` and `c` for `birthday`, but other items may be required in different profiles.  
```

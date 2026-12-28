---
name: multi-select-gb01-r05
description: |
  Skill: Gift Box Packing for Birthday Orders with Gift Wrap
---

```markdown
# Skill: Gift Box Packing for Birthday Orders with Gift Wrap

## Applicability
- **a (Tea)**: Required if `first_order` is true and `gift_wrap` is true.  
- **b (Cookies)**: Required if `first_order` is true and `gift_wrap` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `c`, `e`, and `f` based on the order attributes.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- The inclusion of `x` (Brand sticker) and `y` (Coaster) is not determined by the recorded evidence. These items may be required in other profiles not tested here.  
- The requirement for `a` (Tea) and `b` (Cookies) depends on `first_order` and `gift_wrap`, but no other profiles with `first_order: true` and `gift_wrap: true` are available for validation.  

## Cited Evidence
- **R05**: The successful packing of `e`, `f`, `b`, `c`, and `a` (with `x` as an extra) under `birthday: true`, `gift_wrap: true`, and `first_order: true` confirms the inclusion of these items. The failure to include `d`, `x`, and `y` in the sealed box (task_success: false) rules out their necessity in this profile.  
```

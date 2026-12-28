---
name: multi-select-gb12-r20
description: |
  When to use multi-select-gb12-r20.
---

# Provisional Skill: Gift Box Packing for Order with `gift_wrap: true`

## Applicability
- **a (Tea)**: Never required.  
- **b (Cookies)**: Required when `gift_wrap: true` and `first_order: true`.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Required when `gift_wrap: true` and `courier: true`.  
- **e (Decorative ribbon)**: Untested possibility; evidence rules out based on this trajectory.  
- **f (Extra cushioning pad)**: Always required when `gift_wrap: true`.  
- **x (Brand sticker)**: Unresolved uncertainty; may be required in some cases.  
- **y (Coaster)**: Unresolved uncertainty; may be required in some cases.  

## Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: gift_wrap: true | provides: required items and sealing based on attributes]

## Unresolved Uncertainty
- **e (Decorative ribbon)**: Not included in this trajectory’s successful steps, but may be required in other profiles.  
- **x (Brand sticker)** and **y (Coaster)**: No evidence in this trajectory to confirm their inclusion.  

## Notes
- The sealed box in this trajectory contains `d`, `f`, and `b`, but the `task_success` is false, suggesting additional items may be required (e.g., `e`, `x`, or `y`) in this profile.  
- No definitive rule can be drawn from a single trajectory; alternative explanations remain possible.

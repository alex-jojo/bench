---
name: multi-select-gb10-r16
description: |
  Gift Packing Skill for Profile-23 with reusable gift wrap logic
---

## Gift Packing Skill for Profile-23

### Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `gift_wrap` is false.  
- **e (Decorative ribbon)**: Untested; may depend on `gift_wrap` or other attributes.  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
- **x (Brand sticker)**: Untested; may depend on `member` or other attributes.  
- **y (Coaster)**: Untested; no clear pattern in this trajectory.  

### Packing and Sealing Procedure
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: Packs a, b, f for gift wrap]
2. Pack **c** if `birthday` is true.
3. Pack **d** if `gift_wrap` is false.
4. Seal only after confirming all required items are included and no extras are present.  

### Unresolved Uncertainty
- **e, x, y**: No evidence in this trajectory to confirm their inclusion conditions.  
- **c (Birthday card)**: Missing in R16’s failed attempt, suggesting it is required when `birthday` is true, but this must be validated against other profiles.  

### Key Observations
- **R16 (Trajectory ID: R16)**: The box contained **d, a, b** but lacked **c** (Birthday card), leading to `task_success`: false. This implies **c** is required for `birthday`: true.  
- **Untested Possibility**: **d** might be included when `gift_wrap` is false, but this requires validation against other profiles.  
- **Evidence Rules Out**: Including **e, f, x, y** in this profile (with `gift_wrap`: false, `courier`: true, `member`: true) is not supported by the observed outcome.

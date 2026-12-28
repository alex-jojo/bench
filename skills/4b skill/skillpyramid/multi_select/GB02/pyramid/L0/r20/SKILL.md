---
name: multi-select-gb02-r20
description: |
  Gift Packing Skill for Profile-25
---

```markdown
# Gift Packing Skill for Profile-25

## Supported Rules
- **a (Tea)**: Required when `gift_wrap` is true.  
  - **Evidence**: Packaged in R20 (gift_wrap: true).  
  - **Unresolved**: No other trajectories to confirm.

- **b (Cookies)**: Required when `birthday` is true.  
  - **Evidence**: Packaged in R20 (birthday: true).  
  - **Unresolved**: No other trajectories to confirm.

- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  - **Evidence**: Packaged in R20 (gift_wrap: true).  
  - **Unresolved**: No other trajectories to confirm.

- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
  - **Evidence**: Packaged in R20 (gift_wrap: true).  
  - **Unresolved**: No other trajectories to confirm.

- **c (Birthday card)**: Not required in this profile.  
  - **Evidence**: Not included in R20 (birthday: true, gift_wrap: true).  
  - **Unresolved**: Could be required when `gift_wrap` is false (e.g., if `gift_wrap` is false, but no data to confirm).

- **d (Tasting sample)**: Not required in this profile.  
  - **Evidence**: Not included in R20.  
  - **Unresolved**: No data to infer conditions.

- **x (Brand sticker)**: Not required in this profile.  
  - **Evidence**: Not included in R20.  
  - **Unresolved**: No data to infer conditions.

- **y (Coaster)**: Not required in this profile.  
  - **Evidence**: Not included in R20.  
  - **Unresolved**: No data to infer conditions.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `e`, and `f` if `gift_wrap` is true and `birthday` is true.  
2. **Seal** the box only after confirming the box contains exactly the required items (no extras).  

## Unresolved Uncertainty
- The inclusion of `c (Birthday card)` depends on untested conditions (e.g., `gift_wrap` being false).  
- The inclusion of `d`, `x`, and `y` remains unconstrained by the provided data.  
```

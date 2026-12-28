---
name: multi-select-gb06-r04
description: |
  When to use multi-select-gb06-r04.
---

# Gift Box Packing Skill for Profile-25

## Applicability
- **a (Tea)**: Never required.  
- **b (Cookies)**: Never required.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Never required.  
- **x (Brand sticker)**: Required when `courier` is true.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   [reuse skill: attribute-driven-packing | when: birthday is true, gift_wrap is true, courier is true | provides: packing based on order attributes]
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- The inclusion of `a` and `b` in the failed attempt (R04) suggests they may be **untested possibilities** under certain conditions not captured by the current policy.  
- The absence of `x` in R04 (courier: true) indicates `x` is **required** when `courier` is true, but this is **not confirmed** by other trajectories.  
- The policy may require additional items (e.g., `f` or `y`) under unobserved conditions.  

## Key Evidence
- **R04**: Failed due to missing `x` (courier: true) and inclusion of `a`, `b` (unneeded).  
- **Rules confirmed**: `c` (birthday), `e` (gift_wrap), `x` (courier) are required.  
- **Rules untested**: `a`, `b`, `d`, `f`, `y` are never required.

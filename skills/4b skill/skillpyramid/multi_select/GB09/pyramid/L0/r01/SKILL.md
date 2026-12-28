---
name: multi-select-gb09-r01
description: |
  Provisional Skill: Gift Box Packing Policy
---

```markdown
# Provisional Skill: Gift Box Packing Policy

## Applicability
- **a (Tea)**: Required if `birthday` is true.
- **b (Cookies)**: Required if `birthday` is true.
- **c (Birthday card)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` if the order has `birthday: true` and `courier: true`.
2. **Pack** item `c` if the order has `gift_wrap: true`.
3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `c` (Birthday card) depends on `gift_wrap` being true. In this trajectory, `gift_wrap` is false, so `c` is not included. However, this rule is not tested in other scenarios.
- The presence of `courier: true` requires `f`, but no other trajectories are available to confirm this rule.
- The absence of `d`, `e`, `x`, and `y` in this case does not rule out their potential inclusion under different conditions.
```

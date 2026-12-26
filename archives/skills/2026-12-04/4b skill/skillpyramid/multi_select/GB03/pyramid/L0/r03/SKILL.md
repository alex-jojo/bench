---
name: multi-select-gb03-r03
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **a (Tea)**: Required when `birthday` and `gift_wrap` are both true.
- **b (Cookies)**: Required when `birthday` and `gift_wrap` are both true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `birthday` is true, pack `c`.
   - If `gift_wrap` is true, pack `e`.
   - If both `birthday` and `gift_wrap` are true, pack `a` and `b`.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `a` and `b` is based on the combination of `birthday` and `gift_wrap` being true, but no other trajectories confirm this rule. Alternative explanations (e.g., `gift_wrap` alone requiring `a`/`b`) are not ruled out by this single trajectory.
- The absence of `d`, `f`, `x`, and `y` in the successful box does not definitively confirm they are never required; other trajectories may vary.
```

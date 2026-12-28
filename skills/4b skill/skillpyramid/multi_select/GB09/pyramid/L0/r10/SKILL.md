---
name: multi-select-gb09-r10
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **d (Tasting sample)**: Required when `gift_wrap` is true.
- **a (Tea)**: Untested possibility; included in this case but not confirmed by attributes.
- **b (Cookies)**: Untested possibility; included in this case but not confirmed by attributes.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items `c`, `e`, `f`, `d`, `a`, and `b` if `birthday` is true and `gift_wrap` is true.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)** are included in this case but not explicitly tied to any attribute. Their inclusion may depend on additional factors not captured in the provided data.
- **d (Tasting sample)** is required in this profile but may not be universally mandated by attributes.

## Evidence Cited
- **R10**: Successful packing of `c`, `e`, `f`, `d`, `a`, `b` under `birthday: true` and `gift_wrap: true`. No other trajectories are provided to confirm or refute these conditions.
```

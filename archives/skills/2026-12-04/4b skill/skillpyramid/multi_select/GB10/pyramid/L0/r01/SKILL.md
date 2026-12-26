---
name: multi-select-gb10-r01
description: |
  Gift Packing Skill for Profile-25
---

```markdown
# Gift Packing Skill for Profile-25

## Applicability
- **a (Tea)**: Always required (included in all successful boxes).
- **b (Cookies)**: Required when `first_order` is false (profile-25 has `first_order`: false).
- **c (Birthday card)**: Required when `birthday` is true (profile-25 has `birthday`: true).
- **d (Tasting sample)**: Never required (not included in any successful box).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (profile-25 has `gift_wrap`: true).
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true (profile-25 has `gift_wrap`: true).
- **x (Brand sticker)**: Never required (not included in any successful box).
- **y (Coaster)**: Never required (untested possibility; evidence rules out inclusion in profile-25).

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `c`, `e`, and `f` based on order attributes.
2. **Seal** when the box contains exactly one unit of each required item (a, b, c, e, f) and no others.

## Unresolved Uncertainty
- **y (Coaster)**: Untested possibility in profile-25. Evidence from R01 shows it was packed but not rewarded, suggesting it is unneeded. However, no other trajectories confirm this rule definitively.
- **d (Tasting sample)**: No evidence supports its inclusion or exclusion. It may be context-dependent beyond the five attributes.
```

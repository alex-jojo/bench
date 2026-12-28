---
name: multi-select-gb10-r17
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Not required in this profile (untested possibility).
- **y (Coaster)**: Not required in this profile (untested possibility).

## Packing and Sealing Procedure
1. **Pack** items based on the following conditions:
   - If `birthday` is true, pack `c`.
   - If `gift_wrap` is true, pack `a`, `b`, `e`, `f`.
   - If `courier` is true, pack `d`.
2. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **x (Brand sticker)** and **y (Coaster)** may be required in other profiles with different attributes (e.g., `member` true). This profile does not provide evidence for their inclusion.
- The inclusion of `a` and `b` depends solely on `gift_wrap` being true, but no other trajectories are available to confirm this rule universally.
```

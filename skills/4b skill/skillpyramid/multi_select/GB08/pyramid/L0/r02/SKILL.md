---
name: multi-select-gb08-r02
description: |
  Skill: Gift Box Packing for First Order with Courier Delivery
---

```markdown
# Skill: Gift Box Packing for First Order with Courier Delivery

## Applicability
- **a (Tea)**: Required when `first_order` is true and `courier` is true.
- **b (Cookies)**: Required when `first_order` is true and `courier` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **c (Birthday card)**: Not required in this profile (birthday is true, but gift_wrap is false).
- **d (Tasting sample)**: Not required in this profile.
- **e (Decorative ribbon)**: Not required in this profile.
- **x (Brand sticker)**: Not required in this profile.
- **y (Coaster)**: Not required in this profile.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` if `first_order` is true and `courier` is true.
2. **Seal** the box only after it contains exactly one unit of each required item (`a`, `b`, `f`) and no other items.

## Unresolved Uncertainty
- The inclusion of `f` (Extra cushioning pad) may depend on `courier` being true, but this is not confirmed by other trajectories.
- The absence of `c` (Birthday card) in this profile suggests it may require `gift_wrap` to be true, but this is untested.
- Other items (`d`, `e`, `x`, `y`) are not included in this profile, but their requirements may depend on unobserved attributes or combinations.
```

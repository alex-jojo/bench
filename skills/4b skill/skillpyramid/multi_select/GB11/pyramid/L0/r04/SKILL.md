---
name: multi-select-gb11-r04
description: |
  Gift Packing Skill for Profile-04
---

```markdown
# Gift Packing Skill for Profile-04

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **c (Birthday card)**: Not required when `birthday` is false.
- **e (Decorative ribbon)**: Not required in this profile.
- **f (Extra cushioning pad)**: Not required in this profile.
- **x (Brand sticker)**: Not required in this profile.
- **y (Coaster)**: Not required in this profile.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` based on the `first_order` attribute.
2. **Seal** the box only after confirming it contains exactly one unit of each required item (`a`, `b`, `d`) and no others.

## Unresolved Uncertainty
- The inclusion of `c` (Birthday card) in the sealed box (R04) suggests a possible exception when `birthday` is false, but this is not confirmed by other trajectories. Further data is needed to rule out alternative conditions (e.g., `gift_wrap` or `member` status affecting `c`).
- The role of `member` and `courier` attributes in determining other items (e.g., `x`, `y`) remains untested in this profile.
```

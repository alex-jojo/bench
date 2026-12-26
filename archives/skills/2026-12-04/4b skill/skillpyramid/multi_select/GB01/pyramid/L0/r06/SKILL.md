---
name: multi-select-gb01-r06
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Not required if `gift_wrap` is false.
- **f (Extra cushioning pad)**: Not required.
- **x (Brand sticker)**: Not required.
- **y (Coaster)**: Not required.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `birthday` is true, include `c`.
   - If `first_order` is true, include `a` and `b`.
   - If `courier` is true, include `d`.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: The policy does not explicitly rule out its inclusion in cases where `gift_wrap` is false, though it was not included in this trajectory. Further evidence is needed to confirm its exclusion.
- **x (Brand sticker)**: No trajectory data confirms its inclusion or exclusion, so its status remains unresolved.
```

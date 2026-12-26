---
name: multi-select-gb02-r14
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required if `first_order` is true (based on order attributes).
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Not required in this case (evidence rules this out).
- **x (Brand sticker)**: Not required in this case (evidence rules this out).
- **y (Coaster)**: Not required in this case (evidence rules this out).

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - `birthday` → pack `c`.
   - `first_order` → pack `a` and `b`.
   - `courier` → pack `d` and `f`.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **e, x, y**: No evidence confirms their inclusion in this profile. They may be required in other cases not tested here.
- **d and f**: While included in this case, their inclusion is tied to `courier`, but no other cases are available to confirm this rule.
```

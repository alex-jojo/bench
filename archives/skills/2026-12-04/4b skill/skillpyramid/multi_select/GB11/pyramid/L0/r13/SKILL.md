---
name: multi-select-gb11-r13
description: |
  Gift Packing Skill for Profile-20
---

```markdown
# Gift Packing Skill for Profile-20

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **c (Birthday card)**: Never required if `birthday` is false.
- **e (Decorative ribbon)**: Never required if `gift_wrap` is false.
- **x (Brand sticker)**: Never required if `member` is false.
- **y (Coaster)**: Never required if `gift_wrap` is false.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `f` based on `first_order` and `courier` attributes.
2. **Seal** the box only when it contains exactly one unit of each required item (a, b, d, f) and no others.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: While `gift_wrap` is false, the evidence does not conclusively rule out its inclusion in all cases. It was unneeded in this instance but could be required in others.
- **y (Coaster)**: The policy does not specify a rule for `coaster` when `gift_wrap` is false. Its inclusion in other scenarios remains untested.
```

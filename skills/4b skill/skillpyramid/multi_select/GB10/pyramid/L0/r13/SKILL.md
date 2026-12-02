---
name: multi-select-gb10-r13
description: |
  Gift Packing Skill for Profile-15
---

```markdown
# Gift Packing Skill for Profile-15

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - `first_order` → include `a` and `b`.
   - `birthday` → include `c`.
   - `gift_wrap` → include `d`, `e`, and `f`.
2. **Seal** the box when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **d (Tasting sample)**: While included in the successful attempt, its inclusion is tied to `gift_wrap`. No evidence rules out the possibility that it might also depend on `first_order` or `member`, though the policy limits each item to at most two attributes.
```

---
name: multi-select-gb08-r18
description: |
  Gift Packing Skill for Profile-13
---

```markdown
# Gift Packing Skill for Profile-13

## Applicability
- **a (Tea)**: Required when `first_order` is true and `gift_wrap` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Not included in this case; evidence rules out requirement when `birthday` is true.
- **d (Tasting sample)**: Not included; evidence rules out requirement based on order attributes.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Not included; evidence rules out requirement.
- **x (Brand sticker)**: Not included; evidence rules out requirement.
- **y (Coaster)**: Not included; evidence rules out requirement.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - Pack `a` if `first_order` is true and `gift_wrap` is true.
   - Pack `b` if `first_order` is true.
   - Pack `e` if `gift_wrap` is true.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainties
- The requirement for `c (Birthday card)` when `birthday` is true is not confirmed by this episode. It may depend on additional attributes not considered here.
- The inclusion of `d, f, x, y` could be influenced by unobserved attributes or exceptions not captured in this single episode.
```

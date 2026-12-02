---
name: multi-select-gb06-r02
description: |
  Gift Packing Skill for Profile-12
---

```markdown
# Gift Packing Skill for Profile-12

## Applicability
- **a (Tea)**: Required if `first_order` is true and `gift_wrap` is true.
- **b (Cookies)**: Required if `first_order` is true and `gift_wrap` is true.
- **c (Birthday card)**: Never required (birthday is false).
- **d (Tasting sample)**: Required if `first_order` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack items** based on the order attributes:
   - If `gift_wrap` is true, pack `e` (Decorative ribbon).
   - If `first_order` is true, pack `d` (Tasting sample), `a` (Tea), and `b` (Cookies).
2. **Seal** the box only when the box contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **Items f, x, y**: No evidence confirms their inclusion or exclusion in other profiles. Their absence in this case may be due to unrelated factors (e.g., store policy, customer preferences).
- **Items a and b**: Their inclusion depends on both `first_order` and `gift_wrap`, but this rule may not hold in other profiles with different attribute combinations.
```

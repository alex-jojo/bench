---
name: multi-select-gb02-r04
description: |
  Gift Packing Skill for Profile-14
---

```markdown
# Gift Packing Skill for Profile-14

## Applicability
- **a (Tea)**: Not required by any attribute. Unresolved uncertainty.
- **b (Cookies)**: Not required by any attribute. Unresolved uncertainty.
- **c (Birthday card)**: Not required (birthday is false).
- **d (Tasting sample)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Not required by any attribute. Unresolved uncertainty.
- **x (Brand sticker)**: Not required by any attribute. Unresolved uncertainty.
- **y (Coaster)**: Not required by any attribute. Unresolved uncertainty.

## Packing and Sealing Procedure
1. **Pack** `d` (Tasting sample) if `first_order` is true.
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Seal** the box when it contains exactly one unit of each required item (d and e) and no others.

## Unresolved Uncertainty
- **a**, **b**, **f**, **x**, and **y** are not required by the observed attributes but appear in the successful box. These items may be required under untested conditions or due to policy exceptions not captured in the provided data. Further trajectories are needed to resolve their inclusion criteria.
```

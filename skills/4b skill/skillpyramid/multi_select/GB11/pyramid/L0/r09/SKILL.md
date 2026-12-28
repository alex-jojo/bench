---
name: multi-select-gb11-r09
description: |
  Gift Packing Skill for Profile-13
---

```markdown
# Gift Packing Skill for Profile-13

## Applicability
- **a (Tea)**: Not required. Untested possibility; no attribute directly links to its inclusion.
- **b (Cookies)**: Not required. Untested possibility; no attribute directly links to its inclusion.
- **c (Birthday card)**: Required **if** `birthday` is true. Confirmed by trajectory R09's failure to include it, leading to task_success: false.
- **d (Tasting sample)**: Not required. Untested possibility; no attribute directly links to its inclusion.
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true. Confirmed by trajectory R09's inclusion, which was rewarded.
- **f (Extra cushioning pad)**: Required **if** `first_order` is true. Untested in R09; no evidence in this trajectory.
- **x (Brand sticker)**: Not required. Untested possibility; packed in R09 but not linked to any attribute.
- **y (Coaster)**: Not required. Untested possibility; no evidence in this trajectory.

## Packing and Sealing Procedure
1. **Pack** items based on order attributes:
   - Include `c` if `birthday` is true.
   - Include `e` if `gift_wrap` is true.
   - Include `f` if `first_order` is true.
2. **Seal** the box only when it contains exactly one unit of each required item and no others. No other items (e.g., `a`, `b`, `d`, `x`, `y`) are required unless specified by additional conditions.

## Unresolved Uncertainty
- **x (Brand sticker)**: Untested possibility. No attribute in this trajectory links it to inclusion, but it was packed in R09. Further evidence is needed to confirm its requirement.
- **f (Extra cushioning pad)**: Untested in this trajectory. While `first_order` is true, its inclusion is not confirmed here. Requires additional examples to validate.
```

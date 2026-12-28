---
name: multi-select-gb09-r02
description: |
  Gift Packing Skill for Profile-06
---

```markdown
# Gift Packing Skill for Profile-06

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `first_order` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Not required based on this trajectory.
- **y (Coaster)**: Not required based on this trajectory.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` if `first_order` is true.
2. **Pack** item `c` if `birthday` is true.
3. **Pack** item `e` if `gift_wrap` is true.
4. **Pack** item `f` if `courier` is true.
5. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `x` and `y` is not determined by the given trajectory. They may depend on unobserved attributes or context-specific rules.
- The role of `member` status in determining item inclusion is untested in this trajectory.
```

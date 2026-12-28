---
name: multi-select-gb10-r04
description: |
  Gift Packing Skill for Profile-12
---

```markdown
# Gift Packing Skill for Profile-12

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Never required (birthday is false).
- **d (Tasting sample)**: Never required (no attribute rules it).
- **e (Decorative ribbon)**: Untested possibility (not included in successful box).
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Untested possibility (not included in successful box).
- **y (Coaster)**: Never required (no attribute rules it).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` when `gift_wrap` is true.
2. **Seal** the box only after exactly one unit of each required item is packed (no extras, no missing items).

## Unresolved Uncertainty
- **e (Ribbon)** and **x (Sticker)** may be required in other contexts (e.g., `birthday` true or `courier` true), but evidence from this trajectory rules them out here.
- **d (Tasting sample)** and **y (Coaster)** have no known rules in this profile.

## Evidence
- **R04**: Successful box includes `a`, `b`, `f` when `gift_wrap` is true. No reward for `e` or `x`, suggesting they are untested or irrelevant here.
- **R04**: `first_order` and `gift_wrap` both true, but only `a`, `b`, `f` are packed, not `e` or `x`.
```

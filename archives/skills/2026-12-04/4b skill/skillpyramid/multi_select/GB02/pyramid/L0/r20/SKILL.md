---
name: multi-select-gb02-r20
description: |
  Gift Packing Skill for Profile-25
---

```markdown
# Gift Packing Skill for Profile-25

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true.
- **b (Cookies)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **c (Birthday card)**: Unresolved; not included in this profile but may require `birthday` and `member` both true.
- **d (Tasting sample)**: Unresolved; not included in this profile but may require `first_order` true.
- **x (Brand sticker)**: Unresolved; not included in this profile.
- **y (Coaster)**: Unresolved; not included in this profile.

## Packing & Sealing Procedure
1. **Pack** items based on order attributes:
   - If `gift_wrap` is true: pack `a`, `e`, `f`.
   - If `birthday` is true: pack `b`.
   - If `courier` is true: pack `f`.
2. **Seal** the box only after all required items are packed (no extra items).

## Unresolved Uncertainties
- **c (Birthday card)**: Not included in this profile but may be required when `birthday` and `member` are both true. Evidence from this trajectory rules out `gift_wrap` being a factor here.
- **d (Tasting sample)**: Not included in this profile but may be required when `first_order` is true. No evidence confirms this.
- **x (Brand sticker)** and **y (Coaster)**: No conditions identified in this profile. Further trajectories are needed to confirm inclusion rules.

## Cited Evidence
- **R20**: Successful packing of `a`, `b`, `e`, `f` with `gift_wrap` and `courier` true, `birthday` true. `c`, `d`, `x`, `y` not included.
```

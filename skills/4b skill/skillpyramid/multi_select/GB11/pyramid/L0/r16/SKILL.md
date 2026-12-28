---
name: multi-select-gb11-r16
description: |
  Gift Packing Skill for Profile-15
---

```markdown
# Gift Packing Skill for Profile-15

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Not required in this profile; untested possibility.
- **f (Extra cushioning pad)**: Not required in this profile; untested possibility.
- **x (Brand sticker)**: Not required in this profile; untested possibility.
- **y (Coaster)**: Not required in this profile; untested possibility.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `e` based on the profile attributes.
2. **Seal** the box once all required items are packed (no extras, no missing items).

## Unresolved Uncertainty
- **c (Birthday card)**: Not included in this profile, but may be required in other profiles with `birthday` true and `gift_wrap` true. No evidence confirms or rules this out.
- **f (Extra cushioning pad)**: No evidence links it to any attribute. Could be required in profiles with `courier` true or `member` true, but not confirmed here.
- **x (Brand sticker)** and **y (Coaster)**: No evidence ties them to any attribute. Their inclusion depends on untested conditions.

## Evidence Cited
- **R16**: Successful packing of `a`, `b`, `d`, `e` under `birthday: true`, `gift_wrap: true`, `first_order: true`, `member: true`. Sealing confirmed correctness.
- **Unsuccessful cases**: Not provided, but untested possibilities (e.g., `c`, `f`, `x`, `y`) are not required here.
```

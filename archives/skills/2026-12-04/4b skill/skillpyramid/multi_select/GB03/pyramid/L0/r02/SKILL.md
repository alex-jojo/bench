---
name: multi-select-gb03-r02
description: |
  Gift Packing Skill for Profile-16
---

```markdown
# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required when `courier` is true (based on successful inclusion in the sealed box).
- **b (Cookies)**: Required when `courier` is true (first successful pack earns 1 point).
- **c (Birthday card)**: Not required when `birthday` is false (included in failed box but unneeded).
- **d (Tasting sample)**: Never required (not included in any sealed box).
- **e (Decorative ribbon)**: Not required (included in failed box but unneeded).
- **f (Extra cushioning pad)**: Not required (included in failed box but unneeded).
- **x (Brand sticker)**: Not required (included in failed box but unneeded).
- **y (Coaster)**: Never required (not included in any sealed box).

## Packing and Sealing Procedure
1. **Pack** `a` and `b` if `courier` is true (confirmed in R02).
2. **Do not pack** `c`, `e`, `f`, `x` when `birthday` is false (untested possibility).
3. **Seal** the box only after exactly one unit of each required item is packed.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: May be required in other profiles with `gift_wrap` true (untested).
- **x (Brand sticker)**: Could be required for `member` true (untested).
```

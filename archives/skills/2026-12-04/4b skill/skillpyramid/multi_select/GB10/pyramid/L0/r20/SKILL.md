---
name: multi-select-gb10-r20
description: |
  Gift Packing Skill for Profile-04
---

```markdown
# Gift Packing Skill for Profile-04

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Not required.
- **e (Decorative ribbon)**: Not required.
- **f (Extra cushioning pad)**: Not required.
- **x (Brand sticker)**: Not required.
- **y (Coaster)**: Not required.

## Packing and Sealing Procedure
1. **Pack `a`** if `first_order` is true.
2. **Pack `b`** if `first_order` is true.
3. **Pack `c`** if `birthday` is true.
4. **Seal** the box only after exactly one unit of each required item is packed (no extras).

## Unresolved Uncertainty
- **`f` (Extra cushioning pad)**: Not required in this profile, but could be required if `gift_wrap` is true. The evidence does not confirm this.
- **`x` (Brand sticker)**: Not required here, but its inclusion might depend on `member` status. No evidence in this trajectory.
- **`y` (Coaster)**: Not required here, but could be required for `courier` delivery. No evidence in this trajectory.

## Evidence
- **Trajectory R20**: Failed task due to inclusion of `c` (birthday false) and `f` (unneeded). Rewards for `a` and `b` confirmed as required. Other items packed without reward, indicating they are not required.
- **Policy**: Items are required based on at most two attributes. `a` and `b` are tied to `first_order`; `c` to `birthday`.
```

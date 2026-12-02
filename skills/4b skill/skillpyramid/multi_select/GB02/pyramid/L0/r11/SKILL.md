---
name: multi-select-gb02-r11
description: |
  Gift Packing Skill for Profile-15
---

```markdown
# Gift Packing Skill for Profile-15

## Applicability
- **a (Tea)**: Required if `first_order` and `member` are both true.
- **b (Cookies)**: Required if `first_order` and `member` are both true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `first_order` and `member` are both true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Unresolved; not included in successful box.
- **x (Brand sticker)**: Unresolved; not included in successful box.
- **y (Coaster)**: Unresolved; not included in successful box.

## Packing and Sealing Procedure
1. **Pack items** based on the following rules:
   - If `birthday` is true, pack `c`.
   - If `gift_wrap` is true, pack `e`.
   - If `first_order` and `member` are both true, pack `a`, `b`, and `d`.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **f, x, y**: Not included in the successful box (`R11`). Their inclusion conditions are not determined by this trajectory. They may be required under other attribute combinations (e.g., `courier` or `first_order` alone), but this evidence does not confirm or rule them out.
- **d (Tasting sample)**: While included in `R11`, its inclusion is tied to `first_order` and `member`, but no other trajectory is provided to confirm this rule universally.

## Cited Evidence
- **R11**: Successful packing of `d`, `a`, `c`, `b`, `e` under `birthday=true`, `gift_wrap=true`, `first_order=true`, `member=true`. Sealing confirms the box contains exactly these items.
- **Unresolved**: No other trajectories are provided to test alternative conditions for `f`, `x`, `y`, or `d` beyond the current profile.
```

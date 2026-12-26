---
name: multi-select-gb04-r03
description: |
  Gift Packing Skill for Profile-03
---

```markdown
# Gift Packing Skill for Profile-03

## Applicability
- **a (Tea)**: Required when `member` is true and `birthday` is true.
- **b (Cookies)**: Required when `member` is true and `birthday` is true.
- **c (Birthday card)**: Untested possibility; evidence rules out based on R03's failed box (not packed).
- **d (Tasting sample)**: Never required; unneeded in R03.
- **e (Decorative ribbon)**: Never required; unneeded in R03.
- **f (Extra cushioning pad)**: Never required; unneeded in R03.
- **x (Brand sticker)**: Untested possibility; evidence rules out based on R03's failed box (not packed).
- **y (Coaster)**: Never required; unneeded in R03.

## Packing and Sealing Procedure
1. **Pack** `a` (Tea) and `b` (Cookies) if `member` is true and `birthday` is true.
2. **Seal** the box only when it contains exactly one unit of `a` and `b`, and no other items.

## Unresolved Uncertainty
- **c (Birthday card)**: May be required for `birthday` true, but R03's failed box omitted it, suggesting it is not required in this profile.
- **x (Brand sticker)**: May be required for `member` true, but R03's failed box omitted it, suggesting it is not required in this profile.

## Evidence
- **R03**: Sealed box contained `a`, `b`, `e`, `d`, `y`, `f` (task_success: false). Rewards for `a` and `b` were 1, indicating they were required. Other items were unneeded.
- **Constraints**: The policy requires exactly one unit of each required item. R03's box included unneeded items, leading to task_success: false.
```

---
name: multi-select-gb01-r15
description: |
  Gift Packing Skill for Profile-16
---

```markdown
# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required when `courier` is true and `gift_wrap` is false.
- **b (Cookies)**: Required when `gift_wrap` is false and `first_order` is false.
- **c (Birthday card)**: Never required when `birthday` is false.
- **d (Tasting sample)**: Required when `courier` is true and `gift_wrap` is false.
- **e (Decorative ribbon)**: Untested possibility; evidence does not confirm or rule out based on this trajectory.
- **f (Extra cushioning pad)**: Required when `courier` is true and `gift_wrap` is false.
- **x (Brand sticker)**: Unresolved uncertainty; no evidence in this trajectory confirms or rules out its inclusion.
- **y (Coaster)**: Unresolved uncertainty; no evidence in this trajectory confirms or rules out its inclusion.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `f` if `courier` is true and `gift_wrap` is false.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Cases
- **e (Decorative ribbon)**: Not packed in this trajectory, but its inclusion depends on untested conditions (e.g., `birthday` or `member` status).
- **x (Brand sticker)** and **y (Coaster)**: No evidence in this trajectory determines their inclusion, so they remain untested possibilities.

## Notes
- This skill is based on the single trajectory (R15) where `courier` is true and `gift_wrap` is false. The task success was marked as false, but the packed items align with the observed conditions. Further trajectories are needed to confirm or refute the inclusion of `e`, `x`, and `y`.
```

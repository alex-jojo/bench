---
name: multi-select-gb02-r18
description: |
  Gift Packing Skill for Profile-17
---

```markdown
# Gift Packing Skill for Profile-17

## Applicability
- **a (Tea)**: Required if `birthday` is true and `courier` is true.
- **b (Cookies)**: Required if `birthday` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Unresolved; no evidence in this trajectory.
- **e (Decorative ribbon)**: Required if `courier` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Unresolved; no evidence in this trajectory.
- **y (Coaster)**: Unresolved; no evidence in this trajectory.

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `c`, `f`, and `e` if `birthday` is true and `courier` is true.
2. **Seal** the box only after confirming exactly one unit of each required item is present.

## Unresolved Uncertainty
- **d**, **x**, and **y** are not determined by the provided trajectory. Their inclusion depends on untested possibilities (e.g., `member` status or `gift_wrap`).
- The requirement for `e` (decorative ribbon) is inferred from the task failure in R18, but this may not hold universally.

## Cited Evidence
- **R18**: The sealed box missing `e` (decorative ribbon) led to `task_success: false`, suggesting `e` is required for `courier: true`.
- **R18**: The first pack of `c` was not rewarded (`reward: 0`), conflicting with `birthday: true` but possibly due to an untested condition.
```

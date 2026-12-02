---
name: multi-select-gb02-r15
description: |
  Gift Packing Skill: Profile-02
---

```markdown
# Gift Packing Skill: Profile-02

## Applicability
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `member` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Unresolved (no evidence in this profile).
- **f (Extra cushioning pad)**: Unresolved (no evidence in this profile).
- **x (Brand sticker)**: Required when `member` is true.
- **y (Coaster)**: Required when `member` is true.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - `member` = true → pack `a`, `b`, `x`, `y`.
   - `birthday` = true → pack `c`.
   - `courier` = true → pack `d`.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **e** and **f** are not required in this profile. No evidence from this trajectory confirms their inclusion conditions. Further data is needed to determine their applicability.

## Evidence
- **Trajectory R15**: The box included `c` (unneeded due to `birthday` = false) and `d` (unneeded due to `courier` = false), leading to `task_success` = false. This confirms `c` is required only when `birthday` is true and `d` is required only when `courier` is true.
```

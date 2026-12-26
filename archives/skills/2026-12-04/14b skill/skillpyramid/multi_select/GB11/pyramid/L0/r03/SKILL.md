---
name: multi-select-gb11-r03
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Based on R03)
1. **Birthday Card (c)**: Required when `birthday` is true (observed in R03, included in failed box).
2. **Decorative Ribbon (e)**: Required when `gift_wrap` is true (observed in R03, included in failed box).
3. **Tasting Sample (d)**: Required when `courier` is true (observed in R03, included in failed box).
4. **Tea (a)** and **Cookies (b)**: Required when `member` is true and `first_order` is false (observed in R03, included in failed box).
5. **Coaster (y)**: **Not required** when `gift_wrap` is true (observed in R03, packed but rewarded 0, suggesting exclusion).

#### Packing Procedure
- Pack **exactly one unit** of each required item (c, e, d, a, b) when their conditions are met.
- **Avoid** packing unneeded items like `y` (Coaster) when `gift_wrap` is true.
- Seal the box only when all required items are present and no extras.

#### Uncertainties
- **Unresolved**: No evidence yet confirms whether `f` (Extra cushioning pad) or `x` (Brand sticker) are required under any conditions.
- **Alternative explanations**: The failure in R03 might stem from missing `f` (if courier delivery requires padding) or including `y` (if `first_order` overrides `gift_wrap`). More trajectories are needed to distinguish these.

#### Cited Evidence
- R03: Task failed with box `[d, e, a, b, y, c]` under `birthday=true, gift_wrap=true`. Reward=0 for `y` implies it was unneeded.

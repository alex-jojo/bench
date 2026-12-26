---
name: multi-select-gb04-r03
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Inclusion Conditions
- **a (Tea)**: Always required (observed as first successful pack in R03, reward=1).
- **b (Cookies)**: Always required (observed as first successful pack in R03, reward=1).
- **c (Birthday card)**: Required when `birthday` is true (not included in R03, which had `birthday`: true; task failed, suggesting absence was incorrect).
- **d (Tasting sample)**: Not required (first pack in R03 earned 0 reward, indicating unneeded item).
- **e (Decorative ribbon)**: Required only when `gift_wrap` is true (packed in R03 where `gift_wrap`: false, reward=0; evidence rules out inclusion here).
- **f (Extra cushioning pad)**: Not required (first pack in R03 earned 0 reward).
- **x (Brand sticker)**: Not tested (no evidence of inclusion or exclusion in R03).
- **y (Coaster)**: Not required (first pack in R03 earned 0 reward).

#### Procedure
1. Pack **a (Tea)** and **b (Cookies)** unconditionally.
2. If `birthday` is true, pack **c (Birthday card)**.
3. Do **not** pack **e (Decorative ribbon)** if `gift_wrap` is false.
4. Avoid packing **d, f, y** (no observed requirement in R03).
5. Seal the box only when all required items are included and no unneeded items are present.

#### Uncertainty
- **c (Birthday card)**: R03's failure might indicate omission, but no confirmed rule exists for `birthday`-dependent inclusion.
- **x (Brand sticker)**: No evidence in R03; applicability unknown.
- **e (Decorative ribbon)**: R03 rules out inclusion when `gift_wrap` is false, but no data confirms its use when `gift_wrap` is true.

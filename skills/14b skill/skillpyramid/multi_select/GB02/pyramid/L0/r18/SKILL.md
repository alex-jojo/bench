---
name: multi-select-gb02-r18
description: |
  Skill: Gift Box Packing Policy (Based on R18)
---

### Skill: Gift Box Packing Policy (Based on R18)

#### Inclusion Conditions
- **a (Tea)**: Required in this profile (rewarded as first successful pack). Uncertainty remains about general applicability.
- **b (Cookies)**: Required in this profile (rewarded as first successful pack). Uncertainty remains about general applicability.
- **c (Birthday card)**: **Not required** when `birthday` is true (first pack rewarded 0, indicating unneeded item).
- **d (Tasting sample)**: No evidence for inclusion or exclusion.
- **e (Decorative ribbon)**: No evidence for inclusion or exclusion.
- **f (Extra cushioning pad)**: Required when `courier` is true (rewarded as first successful pack).
- **x (Brand sticker)**: No evidence for inclusion or exclusion.
- **y (Coaster)**: No evidence for inclusion or exclusion.

#### Packing and Sealing Procedure
1. Pack **a (Tea)**, **b (Cookies)**, and **f (Extra cushioning pad)** if `courier` is true.
2. **Avoid** packing **c (Birthday card)** even if `birthday` is true.
3. Seal the box only when it contains exactly the required items (a, b, f in this case).

#### Unresolved Uncertainty
- **a**, **b**, and **f** may be required under other conditions, but this single example cannot confirm general rules.
- **c**'s exclusion when `birthday` is true is confirmed here, but other scenarios may vary.
- No evidence exists for **d**, **e**, **x**, or **y** in this profile.

---
name: multi-select-gb07-r10
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Item Inclusion Rules (Based on R10)
- **a (Tea)**: Included in this profile (first_order=true, gift_wrap=true). No evidence of exclusion.
- **b (Cookies)**: Included in this profile. No evidence of exclusion.
- **c (Birthday card)**: Not included (birthday=false). Excluded when birthday is false.
- **d (Tasting sample)**: Included in this profile. No evidence of exclusion.
- **e (Decorative ribbon)**: Included in this profile. Possibly tied to gift_wrap=true.
- **f (Extra cushioning pad)**: Not included. No evidence of inclusion.
- **x (Brand sticker)**: Not included. No evidence of inclusion.
- **y (Coaster)**: Not included. No evidence of inclusion.

#### Packing Procedure
1. Pack **a (Tea)** and **b (Cookies)** when **first_order=true** and **gift_wrap=true**.
2. Add **d (Tasting sample)** and **e (Decorative ribbon)** if **gift_wrap=true**.
3. Seal the box **only** when all required items are present (per observed failure in R10).

#### Unresolved Uncertainties
- **Why did sealing fail in R10?** The box contained `["a", "b", "e", "d"]`, but `task_success=false`. This suggests missing or extra items are required for this profile, but no alternative trajectories are available to confirm.
- **Are a/b/d/e always required for first_order=true and gift_wrap=true?** This example cannot confirm an "always" rule; other attributes (e.g., courier=true) might alter requirements.

#### Cited Evidence
- **R10**: Task failed with box `["a", "b", "e", "d"]` under profile `first_order=true, gift_wrap=true`. No other trajectories provided for comparison.

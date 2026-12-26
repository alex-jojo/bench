---
name: multi-select-gb11-r18
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

#### Applicability Rules
- **Item `c` (Birthday card)** is **required** when `birthday` is **true**.
- **Item `f` (Extra cushioning pad)** is **required** when `courier` is **true**.
- **Item `a` (Tea)** is **untested** in this case (packed in R18 but task failed; no other trajectories to confirm inclusion/exclusion).
- Other items (`b`, `d`, `e`, `x`, `y`) have **no evidence** of inclusion or exclusion in this profile.

#### Packing Procedure
1. Pack `f` (Extra cushioning pad) if `courier` is true.
2. Pack `c` (Birthday card) if `birthday` is true.
3. Seal the box **only** when the above items are included **exactly once** and no others.

#### Unresolved Uncertainty
- **Item `a` (Tea)** was packed in R18 but did not contribute to task success. No other trajectories are available to determine if it is required or prohibited under these conditions. Alternative explanations include: 
  - `a` was an extraneous addition (e.g., a misinterpretation of the order).
  - `a` is conditionally required under an untested attribute (e.g., `first_order` or `member`).

#### Cited Evidence
- **R18**: Task failed with box `["f", "c", "a"]` under `birthday=true`, `courier=true`. Rewards indicate `f` and `c` were recognized as required (rewarded), but the presence of `a` (rewarded) did not ensure success.

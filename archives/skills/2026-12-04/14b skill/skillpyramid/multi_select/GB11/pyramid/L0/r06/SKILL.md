---
name: multi-select-gb11-r06
description: |
  Gift-Packing Skill for Profile-02
---

### Gift-Packing Skill for Profile-02

#### Item Inclusion Conditions
- **a (Tea)**: Likely required under current conditions (member: true, first_order: false, gift_wrap: false). Reward of 1 for first pack confirms it was needed.
- **b (Cookies)**: Likely required under current conditions. Reward of 1 for first pack confirms it was needed.
- **d (Tasting sample)**: Likely required under current conditions. Reward of 1 for first pack confirms it was needed.
- **e (Decorative ribbon)**: **Not required** when gift_wrap is false. Packing it earned 0 reward, and its inclusion caused task failure.
- **c (Birthday card)**: Not included (birthday: false), consistent with no reward or mention.
- **f, x, y**: No evidence of inclusion or exclusion; status unknown.

#### Procedure
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** (each earns 1 reward on first pack).
2. Do **not** pack **e (Decorative ribbon)** when gift_wrap is false (observed failure in R06).
3. Seal the box only after all required items are included and no unneeded items are added.

#### Uncertainties
- **a, b, d**: Single example cannot confirm these are always required. Other conditions (e.g., courier: true, birthday: true) may alter inclusion.
- **e**: Untested whether required when gift_wrap is true.
- **f, x, y**: No data to determine inclusion/exclusion rules.

#### Cited Evidence
- **R06**: Packing e (Decorative ribbon) with gift_wrap: false led to task failure. Rewards for a, b, d confirm their inclusion as required.

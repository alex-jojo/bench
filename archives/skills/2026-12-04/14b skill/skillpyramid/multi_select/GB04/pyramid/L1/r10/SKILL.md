---
name: multi-select-gb04-r10
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Delegation
---

### Provisional Skill for Gift Box Packing (with Birthday Card Logic Delegated)

#### Item Inclusion Conditions (Based on R10 Profile: `first_order=true`, `gift_wrap=true`)
- **a (Tea)**: Required. First pack rewarded 1 point, and its presence in the box aligns with successful steps in this profile.
- **b (Cookies)**: Required. First pack rewarded 1 point, and its presence in the box aligns with successful steps.
- **c (Birthday card)**: Handled by delegated skill `include-birthday-card-when-birthday-true` based on `birthday` attribute.
- **d (Tasting sample)**: **Not required**. First pack of d earned 0 points, indicating it was unneeded. Its inclusion in the box contributed to the task failure.
- **e (Decorative ribbon)**: Required. First pack rewarded 1 point, and its presence in the box aligns with successful steps.
- **f (Extra cushioning pad)**: No evidence of inclusion or exclusion in this profile.
- **x (Brand sticker)**: No evidence of inclusion or exclusion in this profile.
- **y (Coaster)**: No evidence of inclusion or exclusion in this profile.

#### Packing and Sealing Procedure
1. Pack **a (Tea)**, **b (Cookies)**, and **e (Decorative ribbon)**. Each first pack of these items earns 1 point.
2. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: includes item c if needed]
3. Avoid packing **d (Tasting sample)** in this profile, as it is unneeded and results in a failed task.
4. Seal the box **only** after all required items (a, b, e) are included and no unneeded items (e.g., d) are present.

#### Unresolved Uncertainty
- **Alternative explanations**: The failure in R10 might stem from missing items (e.g., `f` or `x`) or incorrect quantities, but the observation only highlights the presence of `d` as an error. Further data is needed to confirm whether other items (e.g., `f`, `x`, `y`) are conditionally required in this profile. This single trajectory cannot establish always/never rules for items not mentioned in the reward or task failure.

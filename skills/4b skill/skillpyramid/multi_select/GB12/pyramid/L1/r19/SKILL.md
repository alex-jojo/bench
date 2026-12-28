---
name: multi-select-gb12-r19
description: |
  When to use multi-select-gb12-r19.
---

### Skill: Gift Packing Policy for Profile-02

**Applicability:**
- **a (Tea):** Required if `member` is true.
- **b (Cookies):** Required if `member` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `member` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Unresolved; no evidence in this trajectory.
- **y (Coaster):** Unresolved; no evidence in this trajectory.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: evaluating order attributes | provides: item selection and sealing]
2. Seal the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **x (Brand sticker)** and **y (Coaster)** are not included in the successful box for this profile. No evidence rules out their inclusion based on untested conditions (e.g., `first_order` or `member`).
- The policy may vary for other profiles not represented in this trajectory.

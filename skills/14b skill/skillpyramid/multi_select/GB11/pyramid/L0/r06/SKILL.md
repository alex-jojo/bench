---
name: multi-select-gb11-r06
description: |
  Provisional Skill for Gift Packing
---

### Provisional Skill for Gift Packing

**Applicability Rules (based on R06):**

- **Item a (Tea):** Included in the box when `member: true` and `first_order: false`. Reward of 1 suggests it is a required item under these conditions.
- **Item b (Cookies):** Included in the box when `member: true` and `first_order: false`. Reward of 1 suggests it is a required item under these conditions.
- **Item d (Tasting sample):** Included in the box when `member: true` and `first_order: false`. Reward of 1 suggests it is a required item under these conditions.
- **Item e (Decorative ribbon):** Not required when `member: true`, `first_order: false`, `gift_wrap: false`, and `courier: false`. Packing it earned 0 reward, and its inclusion caused the task to fail.

**Packing and Sealing Procedure:**
1. Pack items **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
2. **Do not** pack **e (Decorative ribbon)** under the conditions observed in R06.
3. Seal the box after adding the required items.

**Unresolved Uncertainty:**
- This rule is provisional and based on a single trajectory (R06). No evidence rules out other combinations of attributes (e.g., `gift_wrap: true` or `courier: true`) affecting item inclusion.
- Items **c (Birthday card)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)** are not addressed in this trajectory and may have conditional rules not yet observed.

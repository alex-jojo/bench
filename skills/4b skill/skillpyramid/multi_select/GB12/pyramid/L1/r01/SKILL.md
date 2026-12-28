---
name: multi-select-gb12-r01
description: |
  When to use multi-select-gb12-r01.
---

### Skill: Gift Box Packing for Order Profile (birthday: false, member: true, first_order: false, gift_wrap: false, courier: true)

**Applicability:**
- **a (Tea):** Required for member status (true) and courier delivery (true).
- **b (Cookies):** Required for member status (true) and courier delivery (true).
- **d (Tasting sample):** Required for courier delivery (true).
- **f (Extra cushioning pad):** Required for courier delivery (true).
- **y (Coaster):** Required for courier delivery (true).
- **c (Birthday card):** Not required (birthday: false).
- **e (Decorative ribbon):** Not required (gift_wrap: false).
- **x (Brand sticker):** Unresolved (member: true, but not packed in R01; evidence rules out based on R01's failed task).

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: member=true and courier=true | provides: attribute-driven item selection and sealing]
2. Confirm box contains exactly one unit of each required item (a, b, d, f, y) and no others.

**Unresolved Uncertainty:**
- **x (Brand sticker):** Not included in R01's packed items, but member status (true) may imply inclusion. Evidence from R01 rules out x as required, but alternative explanations (e.g., item-specific policies) remain untested.

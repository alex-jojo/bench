---
name: multi-select-gb12-r18
description: |
  When to use multi-select-gb12-r18.
---

### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `member` is true.
- **d (Tasting sample):** Required if `courier` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **c (Birthday card):** Required if `birthday` is true **and** `gift_wrap` is true.
- **e (Decorative ribbon):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: order attributes are evaluated | provides: item selection and sealing based on attributes]
2. **Seal** the box only when it contains exactly one unit of each required item (as determined by the above rules) and no other items.

**Unresolved Uncertainty:**
- The inclusion of `e`, `x`, and `y` is not determined by any attribute in this trajectory. They may be required under other conditions not observed here or may be optional based on untested factors (e.g., store policy variations not captured in this example). Further trajectories would be needed to confirm their inclusion rules.

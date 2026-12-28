---
name: multi-select-gb12-r06
description: |
  When to use multi-select-gb12-r06.
---

### Skill: Gift Packing for Birthday with Gift Wrap

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: gift_wrap and birthday are true | provides: required item selection and sealing]
2. **Seal** the box once it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` may depend on additional attributes (e.g., `courier` or `member`) not explicitly confirmed in this trajectory. Further evidence is needed to distinguish between `gift_wrap`-based requirements and other potential conditions.
- The absence of `d`, `e`, `x`, and `y` in the sealed box does not definitively rule out their inclusion under different attribute combinations (e.g., `member` or `first_order`).

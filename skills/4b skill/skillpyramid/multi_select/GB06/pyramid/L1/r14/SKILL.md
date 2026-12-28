---
name: multi-select-gb06-r14
description: |
  When to use multi-select-gb06-r14.
---

### Skill: Gift Packing for First Order with Member Status

**Applicability:**
- **a (Tea):** Required when `first_order` is true and `member` is true.
- **b (Cookies):** Required when `first_order` is true and `member` is true.
- **d (Tasting sample):** Required when `first_order` is true and `member` is true.
- **c (Birthday card):** Never required (birthday is false).
- **e (Decorative ribbon):** Never required (no attribute links).
- **f (Extra cushioning pad):** Never required (no attribute links).
- **x (Brand sticker):** Never required (no attribute links).
- **y (Coaster):** Never required (no attribute links).

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: first_order and member are true | provides: attribute-based item packing]
2. **Seal** the box only after confirming exactly one unit of each required item is present and no others.

**Unresolved Uncertainty:**
- The inclusion of `d (Tasting sample)` may depend on `courier` being true, but this is not explicitly confirmed by the given data. Alternative explanations include possible policy variations not captured in the single recorded episode.
- The absence of `e`, `f`, `x`, and `y` in the successful box does not rule out their potential inclusion under different attribute combinations (e.g., `gift_wrap` true or `birthday` true), but these scenarios are not tested in the provided records.

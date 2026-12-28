---
name: multi-select-gb12-r08
description: |
  When to use multi-select-gb12-r08.
---

### Skill: Conditional Packing for Gift Box

**Applicability:**
- **a (Tea):** Required when `member` is true (current case: true).
- **b (Cookies):** Required when `first_order` is true (current case: true).
- **d (Tasting sample):** Required when `courier` is true (current case: true).
- **f (Extra cushioning pad):** Required when `courier` is true (current case: true).
- **c (Birthday card):** Never required (birthday is false).
- **e (Decorative ribbon):** Never required (no attribute ties).
- **x (Brand sticker):** Untested possibility (not packed in this case).
- **y (Coaster):** Untested possibility (not packed in this case).

**Packing Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: order attributes are evaluated | provides: attribute-driven item selection and sealing]
   - This skill handles all attribute checks and item selection logic.

**Sealing Procedure:**
- [reuse skill: attribute-based-item-selection-and-sealing | when: box contains exactly one unit of required items | provides: sealing when criteria are met]
  - Sealing is triggered by the shared skill's validation of exact item counts.

**Unresolved Uncertainty:**
- **x (Brand sticker)** and **y (Coaster)** may be required in other profiles but are not confirmed here. Their inclusion depends on untested attributes (e.g., `gift_wrap` or `birthday`).
- **e (Decorative ribbon)** is never required in this case but could be tied to `gift_wrap` (false) or `birthday` (false), though no evidence supports this.

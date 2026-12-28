---
name: multi-select-gb12-r15
description: |
  When to use multi-select-gb12-r15.
---

### Skill: Gift Packing for Birthday, Courier, and Gift Wrap

**Applicability:**
- **c** (Birthday card): Required when `birthday` is true.
- **f** (Extra cushioning pad): Required when `courier` is true.
- **d** (Tasting sample): Required when `gift_wrap` is true.
- **a** (Tea): Not determined by attributes; included in this case but untested.
- **b** (Cookies): Not determined by attributes; included in this case but untested.
- **e** (Decorative ribbon): Not required in this profile; evidence rules it out.
- **x** (Brand sticker): Not required in this profile; evidence rules it out.
- **y** (Coaster): Not required in this profile; evidence rules it out.

**Packing Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: evaluating order attributes | provides: item selection and sealing procedure]
2. Pack items based on the outcome of the reuse skill.

**Sealing Procedure:**
- [reuse skill: attribute-based-item-selection-and-sealing | when: confirming exact item counts | provides: sealing when one unit of each required item is packed]
- Seal the box only when the reuse skill confirms the box contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **a** and **b** are included in this profile but not linked to any attributes. Their inclusion may depend on other factors not captured in this record.
- **e**, **x**, and **y** are excluded, but their exclusion could be due to policy constraints not explicitly tied to the current attributes.

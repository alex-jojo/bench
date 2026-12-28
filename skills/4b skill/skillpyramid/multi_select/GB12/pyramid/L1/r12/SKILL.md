---
name: multi-select-gb12-r12
description: |
  When to use multi-select-gb12-r12.
---

## Skill: Pack and Seal Gift Box

### Applicability
- **a**: Required if `first_order` is true.
- **b**: Required if `first_order` is true.
- **e**: Required if `gift_wrap` is true.
- **f**: Required if `gift_wrap` is true.
- **c, d, x, y**: Not required under the given conditions.

### Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: checking order attributes | provides: required items and sealing]
2. Seal the box after packing all required items.

### Unresolved Uncertainty
- The inclusion of `c` (Birthday card) is not required when `birthday` is false, as per the order attributes.
- The inclusion of `d`, `x`, and `y` is not required based on the current attributes.

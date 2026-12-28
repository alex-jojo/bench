---
name: multi-select-gb12-r14
description: |
  When to use multi-select-gb12-r14.
---

### Skill: Gift Packing for Birthday and Gift Wrap
**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true and `first_order` is true.
- **b (Cookies):** Required when `gift_wrap` is true and `first_order` is true.
- **d (Tasting sample):** Required when `gift_wrap` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **c (Birthday card):** Not required in this profile (birthday: true, gift_wrap: true). Unresolved: May be required in other profiles with different attributes.
- **f (Extra cushioning pad):** Never required (not included in successful box).
- **x (Brand sticker):** Never required (not included in successful box).
- **y (Coaster):** Never required (not included in successful box).

**Procedure:**
1. [reuse skill: attribute-based-item-selection-and-sealing | when: order attributes are checked | provides: attribute-based item selection and sealing]
2. **Seal** the box only after all required items are packed, ensuring no extras or invalid calls.

**Unresolved Uncertainty:**
- The `birthday` attribute (true) does not mandate the inclusion of `c` (Birthday card) in this profile. Further evidence is needed to confirm if `c` is required under other conditions (e.g., `gift_wrap`: false).
- Items `f`, `x`, and `y` are never required in this profile, but their exclusion may depend on other attributes not tested in this trajectory.

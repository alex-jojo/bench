---
name: multi-select-gb06-r01
description: |
  When to use multi-select-gb06-r01.
---

### Skill: Gift Packing for First Orders with Courier Delivery

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **d (Tasting sample):** Required when `courier` is true.
- **c (Birthday card):** Not required (birthday is false).
- **e (Decorative ribbon):** Not required (gift_wrap is false).
- **f, x, y:** Not required (no attributes in this profile mandate them).

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: first_order: true and courier: true | provides: packing based on attributes]
2. Seal the box only after all required items are packed, ensuring no extra items are added.

**Unresolved Uncertainties:**
- The inclusion of `d` (Tasting sample) for `courier` is based on a single successful episode (R01). No evidence confirms this rule across other profiles.
- The absence of `c` (Birthday card) is inferred from `birthday: false`, but this could be an untested possibility if `birthday` is true in other cases.
- No evidence confirms whether `f`, `x`, or `y` are required in other scenarios (e.g., `member: true` or `gift_wrap: true`).

**Cited Evidence:**
- **R01:** Successful packing of `a`, `b`, and `d` when `first_order: true` and `courier: true`. Sealing confirmed the box contained exactly these items.
- **R01:** No reward for `c`, `e`, `f`, `x`, or `y`, indicating they are unneeded in this profile.

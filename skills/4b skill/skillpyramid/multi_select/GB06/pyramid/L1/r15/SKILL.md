---
name: multi-select-gb06-r15
description: |
  When to use multi-select-gb06-r15.
---

### Skill: Gift Box Packing Policy

**Applicability:**
- **a (Tea):** Required when `member` is true.
- **b (Cookies):** Required when `member` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required when `member` is true.
- **x (Brand sticker):** Required when `member` is true.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: member is true | provides: pack a, b, f, x]
2. [reuse skill: attribute-driven-packing | when: birthday is true | provides: pack c]
3. Do not pack items `d`, `e`, or `y` under any conditions.
4. Seal the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `e` (Decorative ribbon) in the recorded attempt was incorrect, as it is never required. This suggests `e` is not tied to any attribute, but further evidence is needed to confirm.
- The policy for `y` (Coaster) remains untested, as it was never packed in any recorded attempt.

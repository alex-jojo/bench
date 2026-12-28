---
name: multi-select-gb06-r05
description: |
  When to use multi-select-gb06-r05.
---

### Skill: Gift Box Packing Policy for Profile-06

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `first_order` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Unresolved; not included in this case despite `member` being true. No clear condition from evidence.
- **y (Coaster):** Required if `gift_wrap` is true.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: order attributes are met | provides: packing based on order attributes]
2. Seal the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **x (Brand sticker):** Not included in the successful box despite `member` being true. No evidence rules out its inclusion under other conditions (e.g., `courier` or `gift_wrap`). Further data is needed to confirm its inclusion criteria.

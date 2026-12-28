---
name: multi-select-gb02-r02
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **c (Birthday card):** Never required.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** item `e` if `gift_wrap` is true.
2. **Pack** item `f` if `courier` is true.
3. **Pack** items `a` and `b` if `first_order` is true.
4. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `c` (Birthday card) is not determined by any attribute in this case. While `birthday` is true, the card is not included, suggesting it may not be required in this scenario. Further evidence is needed to confirm if `birthday` or other attributes influence its inclusion.
- The presence of `d`, `x`, and `y` in other contexts (not shown here) could require additional attributes not considered in this profile.
```

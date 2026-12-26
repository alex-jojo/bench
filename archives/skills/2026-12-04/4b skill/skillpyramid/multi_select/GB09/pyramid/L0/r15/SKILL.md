---
name: multi-select-gb09-r15
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `member` is true.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. Pack items based on the above rules. For example, if `first_order` is true, pack `a` and `b`. If `member` is true, pack `d`. If `courier` is true, pack `f`.
2. Seal the box only after all required items are packed once, and no additional items are included.

**Unresolved Uncertainty:**
- The rule for `e` (Decorative ribbon) is not tested in this trajectory. It may be required in other scenarios not covered by this data.
- The inclusion of `x` and `y` is not confirmed by any evidence, as they are never packed in this case. They may be required under untested conditions (e.g., `gift_wrap` or `birthday`).
```

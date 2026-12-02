---
name: multi-select-gb12-r15
description: |
  Skill: Gift Packing for Order Attributes
---

```markdown
### Skill: Gift Packing for Order Attributes

**Applicability:**
- **a (Tea):** Required if `member` is true.
- **b (Cookies):** Required if `member` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `courier` is true.
- **f (Extra cushioning pad):** Required if `gift_wrap` is true.
- **e (Decorative ribbon), x (Brand sticker), y (Coaster):** Not required based on this trajectory. Unresolved whether they might be required under other conditions.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `c`, `d`, and `f` based on the order attributes.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `e`, `x`, or `y` is not confirmed by this trajectory. They may be required under other attribute combinations (e.g., `gift_wrap` and `courier` for `e`) but are not observed here. Further trajectories are needed to validate these possibilities.
```

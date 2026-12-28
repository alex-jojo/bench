---
name: multi-select-gb02-r10
description: |
  Skill: Gift Packing for Birthday Orders with First Order
---

```markdown
### Skill: Gift Packing for Birthday Orders with First Order

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **y (Coaster):** Required when `courier` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Never required.
- **x (Brand sticker):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `y`, and `f` if `first_order` is true and `courier` is true.
2. **Pack** item `c` if `birthday` is true.
3. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `d`, `e`, and `x` is not determined by the provided trajectory. These items may be required under untested conditions (e.g., `member` status or `gift_wrap`).
- The requirement for `y` and `f` when `courier` is true is unverified and may depend on additional factors not captured in this trajectory.
```

---
name: multi-select-gb01-r16
description: |
  **Skill:**
---

```markdown
**Skill:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **d (Tasting sample):** Required when `first_order` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **c (Birthday card):** Never required (birthday is false).
- **f (Extra cushioning pad):** Never required (not included in successful box).
- **x (Brand sticker):** Untested possibility; not included in this case.
- **y (Coaster):** Untested possibility; not included in this case.

**Procedure:**
1. Pack `a`, `b`, `d`, and `e` based on `first_order` and `gift_wrap`.
2. Seal when the box contains exactly one unit of each required item.

**Unresolved Uncertainty:**
- `x` and `y` may be required in other scenarios with `member` true, but not in this case.
- `d` (Tasting sample) is required for `first_order`, but its inclusion could also depend on `member` or `courier` in other contexts.
```

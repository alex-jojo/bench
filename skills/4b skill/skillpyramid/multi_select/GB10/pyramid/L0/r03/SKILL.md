---
name: multi-select-gb10-r03
description: |
  Skill: Gift Packing for Birthday with Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday with Gift Wrap

**Applicability:**
- **a (Tea):** Always required.
- **b (Cookies):** Always required.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing Procedure:**
1. **If `birthday` is true**, include `c`.
2. **If `gift_wrap` is true**, include `f`.
3. **Always include `a` and `b`** regardless of attributes.
4. **Exclude all other items** (`d`, `e`, `x`, `y`).

**Sealing Procedure:**
- Call `seal()` only after the box contains exactly one unit of each required item (`a`, `b`, `c`, `f`) and no others.

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` is not tied to any attributes (e.g., `first_order`, `member`, `courier`), but they are always included. This may indicate a fixed policy for standard gift items, which is not explicitly defined by the attributes. Further evidence is needed to confirm if `a` and `b` are always required or if they depend on unobserved attributes.
```

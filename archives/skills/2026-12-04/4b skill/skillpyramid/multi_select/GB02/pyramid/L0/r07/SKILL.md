---
name: multi-select-gb02-r07
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `gift_wrap` is true.
- **b (Cookies):** Required if `first_order` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **c (Birthday card):** Not required in this case (birthday is false).
- **d (Tasting sample):** Not required in this case.
- **f (Extra cushioning pad):** Not required in this case.
- **x (Brand sticker):** Not required in this case.
- **y (Coaster):** Not required in this case.

**Packing and Sealing Procedure:**
1. **Pack** `a` if `gift_wrap` is true.
2. **Pack** `b` if `first_order` is true.
3. **Pack** `e` if `gift_wrap` is true.
4. **Seal** the box only after all required items are packed (no extra items).

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` may also depend on `first_order` and `gift_wrap` in combination, but this is not confirmed by the single trajectory. 
- The requirement for `e` is tied to `gift_wrap`, but other attributes (e.g., `birthday`) could influence it in different cases. 
- Items like `c`, `d`, `f`, `x`, and `y` are not required in this profile, but their inclusion may depend on unobserved attributes or context-specific rules.
```

---
name: multi-select-gb05-r06
description: |
  Skill: Gift Packing for Birthday and Gift Wrap Orders
---

```markdown
### Skill: Gift Packing for Birthday and Gift Wrap Orders

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true and `birthday` is true.
- **b (Cookies):** Required when `gift_wrap` is true and `birthday` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true and `birthday` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `f` if `gift_wrap` and `birthday` are true.
2. **Pack** item `c` if `birthday` is true.
3. **Pack** item `e` if `gift_wrap` is true.
4. **Seal** the box only after all required items are packed (no extra items).

**Unresolved Uncertainty:**
- Items `a`, `b`, `f` could also be required based on `member` or `courier` attributes, but no evidence in this trajectory confirms this. 
- The inclusion of `e` (ribbon) might also depend on `member` status, but this is not confirmed by the given data.
```

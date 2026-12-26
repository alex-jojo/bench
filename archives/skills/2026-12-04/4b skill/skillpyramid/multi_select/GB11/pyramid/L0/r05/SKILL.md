---
name: multi-select-gb11-r05
description: |
  Skill: Gift Packing for Profile-23
---

```markdown
### Skill: Gift Packing for Profile-23

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Always required.
- **c (Birthday card):** Required if `gift_wrap` is true. **Unresolved:** Not included in this case, but may depend on `birthday` or `gift_wrap`.
- **d (Tasting sample):** Required if `courier` is true.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing Procedure:**
1. Pack `b` (Cookies) always.
2. Pack `a` (Tea) if `first_order` is true.
3. Pack `d` (Tasting sample) and `f` (Extra cushioning pad) if `courier` is true.
4. Pack `c` (Birthday card) if `gift_wrap` is true.
5. Seal when the box contains exactly one unit of each required item.

**Sealing Procedure:**
- Call `seal()` only after all required items are packed once and no extras are added.

**Unresolved Uncertainty:**
- The `birthday` attribute (true) does not guarantee inclusion of `c` (Birthday card) unless `gift_wrap` is true. This case may require further testing with `gift_wrap: true` to confirm `c`'s inclusion.
```

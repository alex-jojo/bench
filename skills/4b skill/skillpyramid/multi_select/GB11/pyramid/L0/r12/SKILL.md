---
name: multi-select-gb11-r12
description: |
  Skill: Gift Box Packing Policy for Profile-21
---

```markdown
### Skill: Gift Box Packing Policy for Profile-21

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **c (Birthday card):** Required when `gift_wrap` is true.
- **d (Tasting sample):** Required when `courier` is true.
- **e (Decorative ribbon):** Never required (not included in any recorded box).
- **f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker):** Never required (not included in any recorded box).
- **y (Coaster):** Never required (not included in any recorded box).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `d`, and `f` if `first_order` and `courier` are true.
2. **Pack** item `c` if `gift_wrap` is true.
3. **Seal** the box only after all required items are packed (no extras, no missing items).

**Unresolved Uncertainty:**
- **x (Brand sticker)** and **y (Coaster)** may be required in other scenarios not tested here. The evidence only shows they are never included in this profile.
- **f (Extra cushioning pad)** could be required under additional conditions (e.g., `first_order` and `gift_wrap`), but this is untested.
```

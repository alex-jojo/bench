---
name: multi-select-gb09-r18
description: |
  Skill: Gift Packing for Profile-21
---

```markdown
### Skill: Gift Packing for Profile-21

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Required if `gift_wrap` is true and `birthday` is true (untested in this profile).
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack items** based on the above conditions.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `c (Birthday card)` depends on `gift_wrap` being true, which is unverified in this profile. This condition may vary in other cases.
- The requirement for `d`, `e`, `x`, and `y` is not supported by this trajectory and remains untested.
```

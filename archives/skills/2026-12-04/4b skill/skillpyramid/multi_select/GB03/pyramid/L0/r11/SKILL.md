---
name: multi-select-gb03-r11
description: |
  Skill: Gift Box Packing Rules for Profile-29
---

```markdown
### Skill: Gift Box Packing Rules for Profile-29

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `gift_wrap` is true.
- **e (Decorative ribbon):** Not required in this profile (untested possibility).
- **x (Brand sticker):** Not required in this profile (untested possibility).
- **y (Coaster):** Not required in this profile (untested possibility).

**Packing and Sealing Procedure:**
1. **Pack** items based on the above rules.
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `e`, `x`, or `y` may depend on additional attributes not observed in this profile (e.g., `member`, `courier`). These are untested possibilities and cannot be generalized from a single trajectory.
- The role of `first_order` in requiring `a` and `b` is confirmed here, but its interaction with other attributes (e.g., `gift_wrap`) remains unexplored.
```

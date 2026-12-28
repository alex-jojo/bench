---
name: multi-select-gb04-r18
description: |
  Skill: Gift Box Packing for Birthday, Gift Wrap, and First Order
---

```markdown
### Skill: Gift Box Packing for Birthday, Gift Wrap, and First Order

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `first_order` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Not required.
- **x (Brand sticker):** Not required.
- **y (Coaster):** Not required.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `d` if `first_order` is true.
2. **Pack** item `c` if `birthday` is true.
3. **Pack** item `e` if `gift_wrap` is true.
4. **Seal** the box only when it contains exactly one unit of each required item (as per the above rules) and no others.

**Unresolved Uncertainty:**
- The inclusion of `d (Tasting sample)` is not explicitly tied to any attribute in the policy, though it is included in the successful box when `first_order` is true. This may be a fixed requirement for first orders, but no other trajectories are provided to confirm this.
- The absence of `f`, `x`, and `y` in the successful box does not definitively rule out their inclusion in other scenarios (e.g., different order attributes), but they are not required in this profile.
```

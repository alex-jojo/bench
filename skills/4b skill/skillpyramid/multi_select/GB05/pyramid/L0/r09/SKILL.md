---
name: multi-select-gb05-r09
description: |
  Skill: Gift Box Packing Policy for Profile-15
---

```markdown
### Skill: Gift Box Packing Policy for Profile-15

**Applicability:**
- **c (Birthday card):** Required if `birthday` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **a (Tea), b (Cookies), d (Tasting sample):** Required if `first_order` is true.
- **x (Brand sticker):** Required if `member` is true.
- **y (Coaster):** Required if `courier` is false.

**Packing and Sealing Procedure:**
1. **Pack** items based on the above conditions.
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `a`, `b`, and `d` in the example may depend on untested factors (e.g., store-specific defaults or unrecorded attributes). No other trajectories are provided to confirm this rule universally.
- The presence of `x` (Brand sticker) and `y` (Coaster) may depend on additional, unrecorded policies not tied to the five attributes.
```

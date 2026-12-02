---
name: multi-select-gb10-r07
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Not required. Unverified; included in a failed attempt but not needed for the task.
- **b (Cookies):** Not required. Included in a failed attempt but not needed.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Not required. Not included in any successful box.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker):** Required when `gift_wrap` is true.
- **y (Coaster):** Not required. Not included in any successful box.

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - `birthday` → include `c`.
   - `gift_wrap` → include `e` and `x`.
   - `courier` → include `f`.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **a (Tea):** No evidence confirms it is required. Its inclusion in a failed attempt does not establish a rule.
- **b (Cookies):** No evidence confirms it is required. Its inclusion in a failed attempt does not establish a rule.
- **y (Coaster):** No evidence confirms it is required. Its absence in all attempts suggests it is unneeded.

**Evidence:**
- **Trajectory R07:** Failed due to missing `e` (decorative ribbon) despite including `c`, `f`, `x`, and `b`. This confirms `e` is required when `gift_wrap` is true.
- **Other Trajectories:** Not provided; assumptions are based on this single case.
```

---
name: multi-select-gb04-r12
description: |
  Skill: Gift Box Packing for Courier Delivery
---

```markdown
### Skill: Gift Box Packing for Courier Delivery

**Applicability:**
- **a (Tea):** Required when `courier` is true.
- **b (Cookies):** Required when `courier` is true.
- **c (Birthday card):** Not required when `birthday` is false.
- **d (Tasting sample):** Not required when `gift_wrap` is false.
- **e (Decorative ribbon):** Not required when `gift_wrap` is false.
- **f (Extra cushioning pad):** Not required (no attribute condition).
- **x (Brand sticker):** Not required (no attribute condition).
- **y (Coaster):** Not required when `gift_wrap` is false.

**Packing and Sealing Procedure:**
1. **Pack `a` and `b`** if `courier` is true.
2. **Do not pack `c`, `d`, `e`, `y`, or `f`** if `birthday` is false or `gift_wrap` is false.
3. **Seal** only after confirming the box contains exactly one unit of each required item (a and b) and no others.

**Unresolved Uncertainty:**
- **`f` (Extra cushioning pad):** No attribute conditions are explicitly tied to its inclusion. Its presence in other trajectories may depend on unobserved factors.
- **`x` (Brand sticker):** No attribute conditions are explicitly tied to its inclusion. Its presence in other trajectories may depend on unobserved factors.

**Evidence:**
- In `R12`, `courier` is true, so `a` and `b` are required. The inclusion of `c` (birthday false) and `y` (gift_wrap false) led to a failed task, confirming these conditions.
- `d`, `e`, and `y` were packed but not rewarded, indicating they are unneeded when `gift_wrap` is false.
```

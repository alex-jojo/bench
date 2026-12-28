---
name: multi-select-gb09-r20
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
### Skill: Gift Packing for First Order with Gift Wrap

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `first_order` is true.
- **y (Coaster):** Not required in this profile.

**Packing and Sealing Procedure:**
1. Pack `a` (Tea) if `first_order` is true.
2. Pack `b` (Cookies) if `gift_wrap` is true.
3. Pack `f` (Extra cushioning pad) if `first_order` is true.
4. Seal the box only after all required items are packed (no extra items).

**Unresolved Uncertainty:**
- The requirement for `e` (Decorative ribbon) is untested in this profile. While `gift_wrap` is true, the evidence does not confirm its inclusion in this case.

**Evidence:**
- In **R20**, the box included `y` (Coaster) despite `gift_wrap` being true, leading to `task_success: false`. This indicates `y` is unneeded here.
- The first pack of `y` earned 0 reward, confirming it is not required.
- The required items `a`, `b`, and `f` were packed successfully, aligning with `first_order` and `gift_wrap` attributes.
```

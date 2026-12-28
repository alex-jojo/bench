---
name: multi-select-gb04-r16
description: |
  Skill: Gift Packing for Birthday, Member, and Courier Orders
---

```markdown
### Skill: Gift Packing for Birthday, Member, and Courier Orders

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `courier` is true.
- **c (Birthday card):** Not included in this case; may require `gift_wrap` true (untested).
- **e (Decorative ribbon):** Not included in this case; may require `gift_wrap` true (untested).
- **f (Extra cushioning pad):** Not included in this case; no clear attribute rule.
- **x (Brand sticker):** Not included in this case; no clear attribute rule.
- **y (Coaster):** Not included in this case; no clear attribute rule.

**Packing Procedure:**
1. Pack `a` (Tea) if `first_order` is true.
2. Pack `b` (Cookies) if `birthday` is true.
3. Pack `d` (Tasting sample) if `courier` is true.

**Sealing Procedure:**
- Seal the box only after all required items are packed (no extra items). The box must contain exactly the required items, no more, no less.

**Unresolved Uncertainties:**
- The inclusion of `c`, `e`, `f`, `x`, and `y` depends on unobserved attributes (e.g., `gift_wrap`, `member`, or `first_order` combinations). These items are not required in this case but may be required in other scenarios.
- The policy for `c` (Birthday card) and `e` (Ribbon) may depend on `gift_wrap` being true, but this is untested in this trajectory.
```

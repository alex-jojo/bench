---
name: multi-select-gb06-r09
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **d (Tasting sample):** Required if `gift_wrap` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.

**Packing and Sealing Procedure:**
1. Pack items based on the above conditions.
2. Seal the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainties:**
- **c (Birthday card):** Not included in this case, but `birthday` is false. If `birthday` were true, this item might be required.
- **x (Brand sticker):** Not included, though `member` is true. Possible condition could be `member` or `birthday`, but this is untested.
- **y (Coaster):** Not included; no clear attribute links in this example.

**Evidence:**
- **R09:** Successful packing of `d`, `e`, `a`, `f`, `b` under `gift_wrap: true`, `courier: true`, and `first_order: true`. No reward for `x` or `y`, indicating they are unneeded in this profile.
- **Contradiction:** `member: true` does not trigger inclusion of `x`, suggesting `member` is not a direct condition here.

**Untested Possibilities:**
- `member` might require `x` in other profiles.
- `birthday` might require `c` in other profiles.
```

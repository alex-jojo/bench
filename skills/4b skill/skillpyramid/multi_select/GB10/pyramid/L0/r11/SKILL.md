---
name: multi-select-gb10-r11
description: |
  Skill: Gift Packing for Birthday, First Order, and Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday, First Order, and Courier Delivery

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.
- **a (Tea), b (Cookies):** Required when `first_order` is true.
- **d (Tasting sample), f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker), y (Coaster):** Unconfirmed; evidence from R11 shows they were not included in a successful box, but this may depend on additional attributes.

**Packing and Sealing Procedure:**
1. **Pack** `c` if `birthday` is true.
2. **Pack** `a` and `b` if `first_order` is true.
3. **Pack** `d` and `f` if `courier` is true.
4. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **x (Brand sticker)** and **y (Coaster)** may be required for `courier` delivery, but R11's successful box did not include them. This suggests they might be conditional on other attributes (e.g., `gift_wrap`), but no evidence confirms this. The absence in R11's box does not rule out their inclusion in other profiles.

**Evidence:**
- **R11** (birthday: true, first_order: true, courier: true): Box included `d`, `f`, `a`, `b` but excluded `c`, leading to `task_success: false`. This implies `c` is required for `birthday` true.
- **R11** excluded `x` and `y`, but no profile-specific evidence confirms they are never required. Their inclusion depends on untested possibilities (e.g., `gift_wrap` or `member` status).
```

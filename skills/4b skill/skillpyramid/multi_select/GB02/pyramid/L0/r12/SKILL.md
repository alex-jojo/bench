---
name: multi-select-gb02-r12
description: |
  Skill: Gift Packing for Courier Delivery and First Order
---

```markdown
### Skill: Gift Packing for Courier Delivery and First Order

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **y (Coaster):** Required if `courier` is true.
- **x (Brand sticker):** Required if `courier` is true.
- **c (Birthday card):** Not required (birthday is false).
- **d (Tasting sample):** Not required (gift_wrap is false).
- **e (Decorative ribbon):** Not required (gift_wrap is false).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `f`, `y`, and `x` if the order has `first_order: true` and `courier: true`.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `x (Brand sticker)` for `courier: true` is untested in this trajectory. The example failed to include `x`, but the policy may require it regardless of other attributes. Alternative explanations include `x` being optional or dependent on other factors not captured here.
```

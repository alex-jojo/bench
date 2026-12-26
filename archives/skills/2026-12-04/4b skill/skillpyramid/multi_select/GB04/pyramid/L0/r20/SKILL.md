---
name: multi-select-gb04-r20
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `gift_wrap` is true.
- **b (Cookies):** Required if `gift_wrap` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **d (Tasting sample):** Not required in this profile.
- **e (Decorative ribbon):** Not required in this profile.
- **x (Brand sticker):** Not required in this profile.
- **y (Coaster):** Not required in this profile.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `c`, and `f` based on the order attributes: `gift_wrap`, `birthday`, and `courier`.
2. **Seal** the box only after all required items are packed (one unit each), with no extra items.

**Unresolved Uncertainty:**
- Items `d`, `e`, `x`, and `y` may be required in other profiles not tested here. The evidence does not confirm their inclusion in this case, so their applicability remains untested. 
- The policy allows items to be required by up to two attributes, but this profile only uses one attribute per item, leaving room for alternative conditions in other scenarios.
```

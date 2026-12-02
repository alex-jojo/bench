---
name: multi-select-gb09-r01
description: |
  Skill: Gift Packing for Birthday Orders with Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday Orders with Courier Delivery

**Applicability:**
- **a (Tea):** Required when `birthday` is true and `courier` is true.
- **b (Cookies):** Required when `birthday` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **c (Birthday card):** Not required in this profile (gift_wrap is false).
- **d (Tasting sample):** Not required (no evidence in this profile).
- **e (Decorative ribbon):** Not required (no evidence in this profile).
- **x (Brand sticker):** Not required (no evidence in this profile).
- **y (Coaster):** Not required (no evidence in this profile).

**Packing and Sealing Procedure:**
1. **Pack** `a`, `b`, and `f` if `birthday` is true and `courier` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `c` (Birthday card) depends on `gift_wrap` being true, which is not confirmed here. This remains untested.
- The requirement for `d`, `e`, `x`, and `y` is not established in this profile and may depend on other attributes not observed.
```

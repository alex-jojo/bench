---
name: multi-select-gb10-r19
description: |
  Skill: Gift Packing for Birthday Orders with Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday Orders with Courier Delivery

**Applicability:**
- **a (Tea):** Required when `courier` is true.
- **b (Cookies):** Required when `first_order` is false.
- **c (Birthday card):** Required when `birthday` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **y (Coaster):** Not required (evidence rules this out).
- **d (Tasting sample), e (Decorative ribbon), x (Brand sticker):** Not required (no evidence supports inclusion).

**Packing and Sealing Procedure:**
1. Pack `a`, `b`, `c`, and `f` based on the order attributes.
2. Avoid packing `y`, `d`, `e`, or `x` unless explicitly required by other conditions.
3. Seal the box only after confirming it contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- The inclusion of `y` in the observed box (R19) was untested, as the step was not rewarded. This suggests `y` is not required, but further evidence is needed to confirm.
- The absence of `c` in the sealed box (R19) indicates it may be required for birthday orders, but this is not definitively proven by this single example.
```

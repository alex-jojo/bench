---
name: multi-select-gb10-r06
description: |
  Skill: Gift Packing for Courier Delivery with Gift Wrap
---

```markdown
### Skill: Gift Packing for Courier Delivery with Gift Wrap
**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **c (Birthday card):** Never required (birthday is false).
- **d (Tasting sample):** Never required (no attribute ties).
- **e (Decorative ribbon):** Untested possibility (not included in this case).
- **x (Brand sticker):** Untested possibility (not included in this case).
- **y (Coaster):** Never required (no attribute ties).

**Packing and Sealing Procedure:**
1. **Pack** `a`, `b`, and `f` if `gift_wrap` is true and `courier` is true.
2. **Seal** the box only after confirming exactly one unit of each required item is present.

**Unresolved Uncertainty:**
- **e (Decorative ribbon)** and **x (Brand sticker)** may be required in other scenarios where `gift_wrap` is true, but their inclusion is not confirmed here.
- **d (Tasting sample)** and **y (Coaster)** are not tied to any order attributes and may be irrelevant in this context.

**Evidence:**
- **R06** (successful): `gift_wrap` = true, `courier` = true → packed `a`, `b`, `f`.
- **R06** (failed): No evidence for `e` or `x` being required.
```

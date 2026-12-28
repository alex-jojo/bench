---
name: multi-select-gb11-r08
description: |
  Skill: Gift Packing Policy for Order Attributes
---

```markdown
### Skill: Gift Packing Policy for Order Attributes

**Applicability:**
- **a (Tea):** Required when `first_order` is true and `gift_wrap` is true.
- **b (Cookies):** Required when `first_order` is true and `gift_wrap` is true.
- **c (Birthday card):** Never required (confirmed by `birthday` being false in the recorded order).
- **d (Tasting sample):** Required when `first_order` is true and `gift_wrap` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Never required (not included in the successful box).
- **x (Brand sticker):** Never required (not included in the successful box).
- **y (Coaster):** Never required (not included in the successful box).

**Packing and Sealing Procedure:**
1. **Pack items** based on the order attributes:
   - If `gift_wrap` is true, include **e (Decorative ribbon)**.
   - If `first_order` is true, include **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of **d (Tasting sample)** may depend on additional attributes not explicitly tested in this trajectory. While it was included in the successful box, no other attribute (e.g., `member`, `courier`) is known to influence it.
- The requirement for **a (Tea)** and **b (Cookies)** could also be influenced by `member` or `courier` status, but these are not tested in this case.

**Evidence:**
- The successful box in **R08** includes **a, b, d, e** when `first_order` and `gift_wrap` are true, confirming these items are required under these conditions.
- The absence of **c, f, x, y** in the sealed box rules out their inclusion when `birthday` is false and `gift_wrap` is true.
```

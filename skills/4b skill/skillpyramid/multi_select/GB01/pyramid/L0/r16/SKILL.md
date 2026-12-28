---
name: multi-select-gb01-r16
description: |
  Skill: Gift Box Packing Based on Order Attributes
---

```markdown
### Skill: Gift Box Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Not required if `birthday` is false.
- **d (Tasting sample):** Required if `gift_wrap` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Not required (no attribute in this case).
- **x (Brand sticker):** Not required (no attribute in this case).
- **y (Coaster):** Not required (no attribute in this case).

**Packing and Sealing Procedure:**
1. **Pack items** based on the order attributes:
   - If `first_order` is true, include **a (Tea)** and **b (Cookies)**.
   - If `gift_wrap` is true, include **d (Tasting sample)** and **e (Decorative ribbon)**.
2. **Seal** the box only after all required items are packed, ensuring the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainties:**
- The role of `member` and `courier` attributes is not determined by this trajectory. These could influence packing decisions in other cases.
- The inclusion of **f (Extra cushioning pad)** or **x (Brand sticker)** may depend on unobserved attributes or store-specific policies not reflected in this example.
- The absence of **c (Birthday card)** when `birthday` is false is consistent, but `birthday` being true might require it, though this is untested in this trajectory.
```

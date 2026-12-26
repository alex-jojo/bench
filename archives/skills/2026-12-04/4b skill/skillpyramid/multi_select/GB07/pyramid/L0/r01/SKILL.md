---
name: multi-select-gb07-r01
description: |
  Skill: Gift Packing for Order Attributes
---

```markdown
### Skill: Gift Packing for Order Attributes

**Applicability:**
- **a (Tea):** Required when `member` is true.
- **b (Cookies):** Required when `member` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `courier` is true.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack items** based on the order attributes:
   - If `member` is true, pack `a` (Tea) and `b` (Cookies).
   - If `courier` is true, pack `d` (Tasting sample) and `f` (Extra cushioning pad).
   - If `birthday` is true, pack `c` (Birthday card).
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `e` (Decorative ribbon), `x` (Brand sticker), and `y` (Coaster) is not confirmed by the single trajectory. These items may be required under other untested conditions (e.g., `gift_wrap` or `first_order`) not observed in this case.
- The policy allows for up to two attributes to determine inclusion, but the trajectory does not provide evidence for alternative combinations (e.g., `member` and `courier` together requiring additional items).
```

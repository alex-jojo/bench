---
name: multi-select-gb11-r15
description: |
  Skill: Gift Packing for Birthday and Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday and Gift Wrap

**Applicability:**
- **a (Tea):** Required when `gift_wrap` and `birthday` are both true.
- **b (Cookies):** Required when `gift_wrap` and `birthday` are both true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack items based on attributes:**
   - If `birthday` is true, include `c`.
   - If `gift_wrap` is true, include `e`.
   - If both `birthday` and `gift_wrap` are true, include `a` and `b`.
2. **Seal the box** only after confirming the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` is based on the combination of `gift_wrap` and `birthday`, but no explicit policy rule is provided for this combination. Other scenarios with different attribute combinations may require further validation.
```

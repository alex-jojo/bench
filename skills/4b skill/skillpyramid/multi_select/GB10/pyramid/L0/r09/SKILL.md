---
name: multi-select-gb10-r09
description: |
  Skill: Pack and Seal Based on Order Attributes
---

```markdown
### Skill: Pack and Seal Based on Order Attributes

**Applicability:**
- **a (Tea):** Required when `birthday` is true (confirmed by reward for first pack).
- **b (Cookies):** Required when `birthday` is true (confirmed by reward for first pack).
- **c (Birthday card):** Unneeded (packed but not rewarded; evidence from R09 step 4).
- **d (Tasting sample):** Unneeded (packed but not rewarded; evidence from R09 step 5).
- **e (Decorative ribbon):** Unneeded (packed but not rewarded; evidence from R09 step 3).
- **f (Extra cushioning pad):** Unneeded (not packed; no step label in R09).
- **x (Brand sticker):** Unneeded (not packed; no step label in R09).
- **y (Coaster):** Unneeded (packed but not rewarded; evidence from R09 step 2).

**Packing and Sealing Procedure:**
1. **Pack** `a` and `b` if `birthday` is true (confirmed by R09 rewards).
2. **Seal** the box only after confirming exactly one unit of `a` and `b` are present, with no other items.

**Unresolved Uncertainty:**
- The inclusion of `c` (Birthday card) in R09’s final box contradicts its unneeded status, suggesting a possible policy exception or alternative explanation (e.g., `gift_wrap` being false may override `birthday` requirements, though no evidence supports this). This remains unresolved due to limited data.
```

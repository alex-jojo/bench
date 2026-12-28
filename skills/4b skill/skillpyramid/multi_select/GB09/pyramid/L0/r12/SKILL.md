---
name: multi-select-gb09-r12
description: |
  Skill: Gift Box Packing Policy for Profile-02
---

```markdown
### Skill: Gift Box Packing Policy for Profile-02

**Applicability:**
- **a (Tea):** Required when `member` is true (confirmed in R12).
- **b (Cookies):** Required when `member` is true (confirmed in R12).
- **d (Tasting sample):** Required when `gift_wrap` is false (confirmed in R12).
- **x (Brand sticker):** Required when `member` is true (confirmed in R12).
- **c (Birthday card):** Never required (birthday is false in R12).
- **e (Decorative ribbon):** Unresolved; not included in R12's box despite `gift_wrap` being false.
- **f (Extra cushioning pad):** Unresolved; not included in R12's box.
- **y (Coaster):** Never required (no attribute in R12 triggers it).

**Packing and Sealing Procedure:**
1. **Pack** `a`, `b`, `d`, and `x` if `member` is true and `gift_wrap` is false.
2. **Seal** only after confirming the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **e (Decorative ribbon):** The policy may require it for `gift_wrap` false, but R12's box omitted it. This contradicts the assumption that `gift_wrap` false mandates `e`, leaving it untested.
- **f (Extra cushioning pad):** No attribute in R12 triggers it, but its inclusion could depend on unobserved factors (e.g., `courier` true, which is false here).

**Citation:**
- **R12 (Step 2–5):** Packed `x`, `d`, `b`, `a` when `member` is true and `gift_wrap` is false, but task_success was false, indicating missing items (e.g., `e`). This suggests `e` may be required for `gift_wrap` false, but evidence is inconclusive.
```

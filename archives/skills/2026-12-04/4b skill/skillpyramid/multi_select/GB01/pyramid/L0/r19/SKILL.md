---
name: multi-select-gb01-r19
description: |
  Skill: Gift Packing for Birthday and Member Orders
---

```markdown
### Skill: Gift Packing for Birthday and Member Orders

**Applicability:**
- **a (Tea):** Required when `birthday` is true and `member` is true.
- **b (Cookies):** Required when `birthday` is true and `member` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Not tested; evidence does not confirm inclusion.
- **f (Extra cushioning pad):** Not required; untested possibility (packed in R19 but not confirmed by successful outcomes).
- **x (Brand sticker):** Not tested; evidence does not confirm inclusion.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `c` if `birthday` is true and `member` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **e (Decorative ribbon)** and **x (Brand sticker)** are not confirmed by the recorded evidence. Their inclusion depends on untested conditions.
- **f (Extra cushioning pad)** was packed in R19 but not validated as required, suggesting it may be unneeded in some cases.

**Citation:**
- **R19:** The box contained `f`, `a`, `b`, `c` but task_success was false, indicating `f` is unneeded. Rewards for `a`, `b`, `c` suggest they are required. No evidence confirms `e` or `x` as required.
```

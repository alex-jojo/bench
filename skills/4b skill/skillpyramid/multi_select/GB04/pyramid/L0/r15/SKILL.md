---
name: multi-select-gb04-r15
description: |
  Skill: First Order and Gift Wrap Conditions
---

```markdown
### Skill: First Order and Gift Wrap Conditions

**Applicability:**
- **a (Tea):** Included when `first_order` is true.
- **b (Cookies):** Included when `first_order` is true.
- **d (Tasting sample):** Included when `first_order` is true.
- **c (Birthday card):** Excluded when `birthday` is false.
- **e (Decorative ribbon):** Excluded when `gift_wrap` is false.
- **f (Extra cushioning pad):** Not determined by observed conditions.
- **x (Brand sticker):** Excluded when `gift_wrap` is false.
- **y (Coaster):** Excluded when `gift_wrap` is false.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `d` if `first_order` is true.
2. **Pack** `c` only if `birthday` is true.
3. **Pack** `e`, `x`, or `y` only if `gift_wrap` is true.
4. **Seal** the box when it contains exactly one unit of each required item (as per the policy).

**Unresolved Uncertainty:**
- **f (Extra cushioning pad):** No observed conditions in this trajectory. Could be included based on `member` or `courier`, but evidence is insufficient.
- **e (Decorative ribbon):** While `gift_wrap` is false, its exclusion is not explicitly tied to any attribute in this case. Could be related to `member` or `courier` in other scenarios.

**Evidence Cited:**
- **R15 (Trajectory ID):** The successful box includes `a`, `b`, `d` when `first_order` is true and `gift_wrap` is false. Excludes `c`, `e`, `x`, `y` under these conditions. No evidence for `f` or `e` beyond `gift_wrap`.
```

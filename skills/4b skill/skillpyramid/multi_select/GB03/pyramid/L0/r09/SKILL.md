---
name: multi-select-gb03-r09
description: |
  Skill: Gift Box Packing Rules for Profile-30
---

```markdown
### Skill: Gift Box Packing Rules for Profile-30

**Applicability:**
- **a (Tea):** Required if `first_order` is true and `member` is true.
- **b (Cookies):** Required if `gift_wrap` is true.
- **c (Birthday card):** Never required (birthday is false).
- **d (Tasting sample):** Required if `first_order` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Unresolved (not packed in this case, but may depend on `member`).
- **y (Coaster):** Never required (rewarded 0 in this episode).

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - `first_order` and `member` → pack `a` and `d`.
   - `gift_wrap` → pack `b`, `e`.
   - `courier` → pack `f`.
2. **Seal** the box only after confirming exactly one unit of each required item (no extras, no missing items).

**Unresolved Uncertainty:**
- **x (Brand sticker):** Not packed in this episode, but may be required if `member` is true. No evidence confirms or rules this out definitively.

**Citation:**
- Trajectory R09 (step 6): Sealed box included `a`, `b`, `f`, `y`, `d` but excluded `e`, leading to `task_success`: false. This indicates `e` is required for `gift_wrap` (true), while `y` is untested and not required.
```

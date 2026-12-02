---
name: multi-select-gb11-r01
description: |
  Skill: Gift Packing for Member with Courier Delivery
---

```markdown
### Skill: Gift Packing for Member with Courier Delivery

**Applicability:**
- **a (Tea):** Required when `member` is true and `courier` is true.
- **b (Cookies):** Required when `member` is true and `courier` is true.
- **d (Tasting sample):** Required when `courier` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker):** Required when `member` is true.
- **c (Birthday card):** Never required when `birthday` is false.
- **y (Coaster):** Untested possibility; evidence does not confirm or rule it out for this profile.

**Packing and Sealing Procedure:**
1. Pack `a`, `b`, `d`, `f`, and `x` if `member` is true and `courier` is true.
2. Seal the box only after all required items are packed once (no duplicates, no extras).
3. Do not include `c` or `y` unless explicitly required by other attributes (e.g., `birthday` is true).

**Unresolved Uncertainty:**
- **y (Coaster):** No evidence confirms its inclusion in this profile. It may be required in other scenarios not tested here.

**Evidence Cited:**
- **R01 (Step 1–6):** Required items `a`, `b`, `d`, `x`, `f` were packed and rewarded. `c` was excluded (birthday: false), and `y` was not included. The sealed box had 5 items, but task_success was false, possibly due to an unobserved requirement or system error.
```

---
name: multi-select-gb10-r18
description: |
  Skill: Gift Box Packing Policy for Profile-30
---

```markdown
### Skill: Gift Box Packing Policy for Profile-30

**Applicability:**
- **f (Extra cushioning pad):** Required when `courier` is true (as per courier delivery needs).
- **e (Decorative ribbon):** Required when `gift_wrap` is true (for wrapping).
- **b (Cookies):** Required when `first_order` is true (for first-time customers).
- **x (Brand sticker):** Required when `member` is true (for store members).
- **d (Tasting sample):** Unresolved; included in this case but not required by attributes.
- **a (Tea), c (Birthday card), y (Coaster):** Not required under current attributes.

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - `courier` → `f`
   - `gift_wrap` → `e`
   - `first_order` → `b`
   - `member` → `x`
2. **Seal** only after confirming the box contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **d (Tasting sample):** Included in this trajectory but not tied to any tested attribute. May be required under untested conditions (e.g., `gift_wrap` + `courier`), but evidence does not confirm this.
- **y (Coaster):** Not included in this case, but could be required for `gift_wrap` or `courier` under untested scenarios.

**Cited Evidence:**
- **R18 (Step 5):** Sealed box contained `f`, `b`, `d`, `e` but failed due to missing `x` (member requirement). This suggests `x` is required when `member` is true, though it was not packed here.
- **R18 (Steps 1–4):** `f`, `b`, `d`, `e` were packed, indicating `d` may be included in some cases but not tied to tested attributes.
```

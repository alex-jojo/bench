---
name: multi-select-gb01-r13
description: |
  Skill: Gift Box Packing Rules for Profile-30
---

```markdown
### Skill: Gift Box Packing Rules for Profile-30

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true (based on packing in this attempt).
- **b (Cookies):** Required when `member` is true (packed in this attempt).
- **c (Birthday card):** Never required (birthday is false).
- **d (Tasting sample):** Required when `gift_wrap` is true (packed in this attempt).
- **e (Decorative ribbon):** Required when `gift_wrap` is true (packed in this attempt).
- **f (Extra cushioning pad):** Required when `courier` is true (packed in this attempt).
- **x (Brand sticker):** Never required (rewarded 0 for packing, indicating unneeded).
- **y (Coaster):** Required when `first_order` is true (unpacked in this attempt, leading to task_success: false).

**Packing and Sealing Procedure:**
1. Pack items based on the order attributes:
   - `gift_wrap` → include `d`, `e`, `a` (if applicable).
   - `member` → include `b`.
   - `courier` → include `f`.
   - `first_order` → include `y`.
2. Seal only when the box contains exactly one unit of every required item (no extras, no missing items).

**Unresolved Uncertainty:**
- **a (Tea):** Its inclusion may depend on `gift_wrap` and `member` (two attributes), but the recorded attempt includes it without explicit confirmation. A single example cannot confirm this rule universally.
- **y (Coaster):** While `first_order` is true, the recorded attempt omitted it, leading to a failed task. This suggests `y` is required for `first_order`, but the evidence is limited to this profile.

**Tested Possibility:**  
- `x (Brand sticker)` is ruled out as required (reward 0 for packing).

**Untested Possibility:**  
- `a (Tea)` may be required for `gift_wrap` and `member`, but this requires further validation across multiple profiles.
```

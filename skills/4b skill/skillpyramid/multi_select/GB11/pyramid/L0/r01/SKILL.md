---
name: multi-select-gb11-r01
description: |
  Skill: Gift Packing for Courier Delivery with Member Status
---

```markdown
### Skill: Gift Packing for Courier Delivery with Member Status

**Applicability:**
- **a (Tea):** Required when `member` is true and `courier` is true.
- **b (Cookies):** Required when `member` is true.
- **d (Tasting sample):** Required when `courier` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker):** Ruled out in this case (gift_wrap is false), but untested in other profiles.
- **y (Coaster):** Untested; not included in this episode.

**Packing and Sealing Procedure:**
1. **Pack** items based on the above conditions.
2. **Seal** only when the box contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **x (Brand sticker):** May be required when `gift_wrap` is true (untested in this profile).
- **y (Coaster):** No evidence in this episode to determine its inclusion conditions.

**Evidence Cited:**
- **R01:** `courier` is true, `member` is true, `gift_wrap` is false. Items `a`, `b`, `d`, `f` were packed (rewarded), while `x` was packed but penalized (reward 0). This suggests `x` is not required here, but `y` is untested.
```

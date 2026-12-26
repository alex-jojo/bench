---
name: multi-select-gb11-r14
description: |
  Skill: Gift Packing Based on Gift Wrap and Birthday Attributes
---

```markdown
### Skill: Gift Packing Based on Gift Wrap and Birthday Attributes

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `gift_wrap` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Not required in this profile; untested possibility.
- **x (Brand sticker):** Not required in this profile; untested possibility.
- **y (Coaster):** Not required in this profile; untested possibility.

**Packing and Sealing Procedure:**
1. **Pack items** `a`, `b`, `d`, and `e` if `gift_wrap` is true.
2. **Pack item** `c` if `birthday` is true.
3. **Seal** the box only when it contains exactly one unit of each required item (based on the above rules) and no extras.

**Unresolved Uncertainty:**
- **f, x, y:** No evidence in this trajectory confirms or rules out their inclusion. They may be required under other untested conditions (e.g., `member`, `first_order`, or `courier`). Further trajectories are needed to validate these possibilities.

**Evidence Cited:**
- **R14:** Successful sealing with `gift_wrap`=true and `birthday`=false. Box contains `a`, `b`, `d`, `e` (no `c`, `f`, `x`, `y`). This confirms `c` is not required when `birthday`=false and `gift_wrap`=true. Items `a`, `b`, `d`, `e` are included under `gift_wrap`=true, but no other attributes are explicitly tied to them in this case.
```

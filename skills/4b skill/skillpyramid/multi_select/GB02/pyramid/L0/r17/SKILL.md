---
name: multi-select-gb02-r17
description: |
  Skill: Gift Box Packing Rules for Profile-28
---

```markdown
### Skill: Gift Box Packing Rules for Profile-28

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `courier` is true and `gift_wrap` is true.
- **c (Birthday card):** Not required (birthday is false).
- **d (Tasting sample):** Not required (no attribute links).
- **x (Brand sticker):** Not required (no attribute links).
- **y (Coaster):** Not required (no attribute links).

**Packing and Sealing Procedure:**
1. **Pack items** based on the above rules, ensuring each required item is included once.
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` may also depend on `gift_wrap` (untested possibility).
- The role of `courier` in requiring `f` is confirmed, but `f` could also depend on `first_order` (alternative explanation).

**Evidence:**
- **R17:** `first_order`=true, `gift_wrap`=true, `courier`=true. Box includes `a`, `b`, `e`, `f` (aligned with rules above).
- **No conflicting evidence** in this single trajectory; rules are provisional.
```

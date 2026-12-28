---
name: multi-select-gb09-r13
description: |
  Skill: Gift Packing for Birthday with Member Status
---

```markdown
### Skill: Gift Packing for Birthday with Member Status

**Applicability:**
- **a (Tea):** Required when `birthday` is true and `member` is true.
- **b (Cookies):** Required when `birthday` is true and `member` is true.
- **d (Tasting sample):** Required when `birthday` is true and `member` is true.
- **c (Birthday card):** Not required in this case (evidence rules this out).
- **e (Decorative ribbon):** Not required (untested possibility).
- **f (Extra cushioning pad):** Not required (untested possibility).
- **x (Brand sticker):** Not required (untested possibility).
- **y (Coaster):** Not required (untested possibility).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `d` if `birthday` is true, `member` is true, and `gift_wrap` is false.
2. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `c` (Birthday card) is not confirmed in this case, though `birthday` is true. This may depend on additional attributes not captured in this profile.
- The requirement for `e`, `f`, `x`, or `y` remains unverified and could vary based on other factors not specified in this trajectory.
```

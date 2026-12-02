---
name: multi-select-gb02-r04
description: |
  Skill: Gift Box Packing Rules for Profile-14
---

```markdown
### Skill: Gift Box Packing Rules for Profile-14

**Applicability:**
- **a (Tea):** Required if `member` and `first_order` are true.
- **b (Cookies):** Required if `first_order` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `gift_wrap` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Unresolved; not included in this case.
- **x (Brand sticker):** Unresolved; not included in this case.
- **y (Coaster):** Unresolved; not included in this case.

**Packing and Sealing Procedure:**
1. **Pack items** based on the above conditions.
2. **Seal** the box only when it contains exactly one unit of every required item (as determined by the order attributes) and no other items.

**Unresolved Uncertainties:**
- **f, x, y:** Not included in the successful box for this profile, but their inclusion conditions are not determined by the current data. They may depend on untested combinations of attributes (e.g., `gift_wrap` and `member` for `f`).

**Evidence:**
- **R04 (Success):** Box contains `a`, `b`, `d`, `e` when `member=true`, `first_order=true`, `gift_wrap=true`, and `birthday=false`. This aligns with the conditions for `a`, `b`, `d`, and `e`.
- **R04 (Failure):** No evidence for `f`, `x`, or `y` in this case, so their inclusion remains unverified.
```

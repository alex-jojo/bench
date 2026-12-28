---
name: multi-select-gb08-r03
description: |
  Skill: Gift Packing for First Order Members (Birthday: No, Gift Wrap: No)
---

```markdown
### Skill: Gift Packing for First Order Members (Birthday: No, Gift Wrap: No)
**Applicability:**
- **a (Tea):** Required if `first_order` is true and `member` is true.
- **b (Cookies):** Required if `first_order` is true and `member` is true.
- **f (Extra cushioning pad):** Required if `first_order` is true.
- **x (Brand sticker):** Required if `member` is true.
- **y (Coaster):** Required if `member` is true.
- **c (Birthday card):** Never required (birthday is false).
- **d (Tasting sample):** Never required (no attribute links).
- **e (Decorative ribbon):** Untested possibility; evidence rules it out in this profile.

**Packing Procedure:**
1. Pack `a`, `b`, `f`, `x`, and `y` based on `first_order` and `member` attributes.
2. Avoid `c`, `d`, and `e` unless untested conditions apply.

**Sealing Procedure:**
- Seal only after confirming exactly one unit of each required item (`a`, `b`, `f`, `x`, `y`) and no extras.

**Unresolved Uncertainty:**
- `e (Decorative ribbon)` may be required in other profiles, but evidence here rules it out for this specific order (birthday: false, gift_wrap: false). Further data is needed to confirm its inclusion in other contexts.
```

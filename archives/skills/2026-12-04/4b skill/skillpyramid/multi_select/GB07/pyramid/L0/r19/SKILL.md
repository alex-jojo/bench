---
name: multi-select-gb07-r19
description: |
  Skill: Gift Packing for Member and First Order
---

```markdown
### Skill: Gift Packing for Member and First Order

**Applicability:**
- **a (Tea):** Required for `first_order` (true) and `member` (true).
- **b (Cookies):** Required for `first_order` (true).
- **c (Birthday card):** Never required (birthday: false).
- **d (Tasting sample):** Required for `first_order` (true).
- **e (Decorative ribbon):** Required for `member` (true) and `first_order` (true).
- **f (Extra cushioning pad):** Required for `first_order` (true).
- **x (Brand sticker):** Untested possibility (member: true, but not included in this episode).
- **y (Coaster):** Required for `first_order` (true).

**Packing and Sealing Procedure:**
1. **Pack** `a`, `b`, `d`, `e`, `f`, and `y` if `first_order` is true and `member` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item (no extras, no missing items).

**Unresolved Uncertainty:**
- **x (Brand sticker):** Not included in this episode despite `member` being true. The evidence does not confirm whether `member` always requires `x` (untested possibility) or if it is conditionally required by another attribute (e.g., `gift_wrap` or `courier`, which are false here). The failed task suggests `x` might be required, but this remains unconfirmed. 

**Policy Constraints:**
- Items are packed based on `first_order` and `member` attributes, with `e` (ribbon) included for decoration regardless of `gift_wrap` (false).
- No item is removed once packed; all steps must be valid (no invalid calls).
```

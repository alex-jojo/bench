---
name: multi-select-gb12-r13
description: |
  Skill: Pack and Seal Gift Box Based on Order Attributes
---

```markdown
### Skill: Pack and Seal Gift Box Based on Order Attributes

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true (supported by R13, step 3).
- **b (Cookies):** Required when `gift_wrap` is true (supported by R13, step 4).
- **c (Birthday card):** Required when `birthday` is true (supported by R13, step 2).
- **e (Decorative ribbon):** Required when `gift_wrap` is true (supported by R13, step 1).
- **d (Tasting sample), f (Extra cushioning pad), x (Brand sticker), y (Coaster):** Not required in this case (untested, no evidence in R13).

**Procedure:**
1. Pack `a`, `b`, `c`, and `e` if `gift_wrap` is true and `birthday` is true (as in R13).
2. Seal the box once all required items are packed (no other items allowed).

**Unresolved Uncertainties:**
- Items `d`, `f`, `x`, and `y` may be required in other scenarios not tested here.
- The inclusion of `a` and `b` depends on `gift_wrap` being true, but this rule is unverified in other cases.
- The policy may involve combinations of two attributes (e.g., `gift_wrap` and `birthday`) for some items, but this is not confirmed.
```

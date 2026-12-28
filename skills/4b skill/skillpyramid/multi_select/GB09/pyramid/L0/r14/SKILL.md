---
name: multi-select-gb09-r14
description: |
  Skill: Gift Packing for Birthday Orders with Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday Orders with Gift Wrap

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `first_order` and `member` are true.
- **a (Tea):** Required when `first_order` and `member` are true (untested possibility).
- **d (Tasting sample):** Required when `first_order` and `member` are true (untested possibility).
- **f (Extra cushioning pad), x (Brand sticker), y (Coaster):** Not required in this profile (untested possibility).

**Packing and Sealing Procedure:**
1. **Pack** `c` (Birthday card) if `birthday` is true.
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Pack** `b` (Cookies), `a` (Tea), and `d` (Tasting sample) if `first_order` and `member` are true.
4. **Seal** the box only after all required items are packed, ensuring no extras.

**Unresolved Uncertainty:**
- The inclusion of `a`, `d`, and `b` depends on `first_order` and `member`, but this rule is untested in other profiles.
- The exclusion of `f`, `x`, and `y` may not apply universally; further evidence is needed.

**Evidence Cited:**
- **R14:** Successful packing of `c`, `b`, `e`, `a`, `d` under `birthday=true`, `gift_wrap=true`, `first_order=true`, `member=true`. No evidence for `f`, `x`, or `y` in this profile.
```

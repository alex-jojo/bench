---
name: multi-select-gb11-r14
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
### Skill: Gift Packing for First Order with Gift Wrap
**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **d (Tasting sample):** Required when `gift_wrap` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **c (Birthday card):** Not required in this profile (birthday is false).
- **f (Extra cushioning pad):** Not required in this profile (not mentioned in successful box).
- **x (Brand sticker):** Not required in this profile (not included in successful box).
- **y (Coaster):** Not required in this profile (not included in successful box).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `d`, and `e` if `first_order` is true and `gift_wrap` is true.
2. **Seal** the box only after all required items are packed once, with no extras.

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` may also depend on `member` status (true in this case), but this is not confirmed by the evidence.
- The requirement for `d` (tasting sample) is untested in other profiles with `gift_wrap` true.
- `f` (cushioning pad) is not required here, but its inclusion could depend on `courier` (true in this case), which is unverified.
```

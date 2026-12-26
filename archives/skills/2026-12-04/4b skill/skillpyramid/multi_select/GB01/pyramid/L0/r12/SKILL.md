---
name: multi-select-gb01-r12
description: |
  Skill: Gift Box Packing for Birthday with Gift Wrap and First Order
---

```markdown
### Skill: Gift Box Packing for Birthday with Gift Wrap and First Order

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `gift_wrap` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `c`, `d`, and `e` based on the order attributes:
   - `a` and `b` if `first_order` is true.
   - `c` if `birthday` is true.
   - `d` and `e` if `gift_wrap` is true.
2. **Seal** the box once it contains exactly one unit of each required item (no extras, no missing items).

**Unresolved Uncertainty:**
- **d (Tasting sample):** While included in the successful box when `gift_wrap` is true, no explicit attribute directly links it to `gift_wrap`. It may be an exception or require further validation against other trajectories.

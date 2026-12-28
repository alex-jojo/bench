---
name: multi-select-gb04-r20
description: |
  Skill: Gift Box Packing for Order Attributes
---

```markdown
### Skill: Gift Box Packing for Order Attributes

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `f` when `gift_wrap` is true.
2. **Pack** item `c` when `birthday` is true.
3. **Seal** the box only after all required items are packed (exactly one unit of each required item, no extras).

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` is not explicitly tied to any order attribute (e.g., `first_order`, `member`, `courier`). While `gift_wrap` is true in this case, the policy does not definitively link `a` and `b` to `gift_wrap` in other scenarios. Alternative explanations (e.g., general gift items) are possible but untested.

**Citation:**
- Trajectory `R20` (step 5): Successful packing of `f`, `a`, `c`, `b` with `gift_wrap` and `birthday` true. Sealing confirms the box contains exactly these items. No other items are packed, and no evidence contradicts the inclusion of `a` and `b` in this profile.

---
name: multi-select-gb04-r15
description: |
  Skill: Gift Box Packing Based on Order Attributes
---

```markdown
### Skill: Gift Box Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `first_order` is true.
- **e (Decorative ribbon):** Required when `birthday` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **x (Brand sticker):** Unresolved; not included in this profile (member: true, courier: false), but may require `member` and `courier` (untested).
- **y (Coaster):** Required when `courier` is true.

**Packing and Sealing Procedure:**
1. **Pack** items based on the above conditions.
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

**Unresolved Uncertainty:**
- **x (Brand sticker):** Not included in this profile, but its inclusion may depend on `member` and `courier` (untested). No evidence rules this out definitively.
- **e (Decorative ribbon):** Included in profiles with `birthday` true, but not tested in this case.
```

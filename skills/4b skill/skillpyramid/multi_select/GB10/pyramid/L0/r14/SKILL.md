---
name: multi-select-gb10-r14
description: |
  Skill: Gift Box Packing Policy for Profile-14 Trajectory
---

```markdown
### Skill: Gift Box Packing Policy for Profile-14 Trajectory

**Applicability:**
- **a (Tea):** Required when `first_order` is true and `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `gift_wrap` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **x (Brand sticker):** Not required in this case (evidence rules this out).
- **y (Coaster):** Not required in this case (evidence rules this out).

**Packing and Sealing Procedure:**
1. **Pack** items based on the above conditions.
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

**Unresolved Uncertainty:**
- **x (Brand sticker):** Untested possibility that `member` being true might require it, but evidence from this trajectory rules it out.
- **y (Coaster):** Untested possibility that `gift_wrap` or `first_order` might require it, but evidence from this trajectory rules it out.

**Evidence Cited:**
- Trajectory ID: `R14` (successful task_success with box: `["b", "d", "f", "e", "a"]`).
- Conditions derived from the order attributes: `birthday: false`, `member: true`, `first_order: true`, `gift_wrap: true`, `courier: false`.
```

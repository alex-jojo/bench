---
name: multi-select-gb05-r11
description: |
  Gift-Packing Skill for Profile-09 with conditional item logic
---

## Gift-Packing Skill for Profile-09 with Conditional Item Logic

### Applicability Rules
- **Item c (Birthday card)**: Required when `birthday == true` (confirmed by R11: birthday is true, included in successful box).
- **Item e (Decorative ribbon)**: Required when `gift_wrap == true` (confirmed by R11: gift_wrap is true, included in successful box).
- **Items a (Tea) and b (Cookies)**: Possibly required when `gift_wrap == true` (untested; included in R11 but no other examples confirm this rule).
- **Items d, f, x, y**: No inclusion or exclusion established in this case (unresolved; not present in R11's successful box).

### Packing and Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: gift_wrap == true or birthday == true | provides: conditional item inclusion based on order attributes]
2. **Seal** the box only when it contains exactly the required items (no extras, no omissions).

### Unresolved Uncertainty
- The inclusion of `a` (Tea) and `b` (Cookies) depends on `gift_wrap == true`, but this rule has not been validated against other trajectories. Their presence in R11 may be coincidental or tied to unobserved attributes (e.g., `first_order` or `member`). Further testing is required to confirm.

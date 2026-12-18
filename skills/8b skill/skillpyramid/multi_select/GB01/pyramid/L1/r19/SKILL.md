---
name: multi-select-gb01-r19
description: |
  Gift Packing Skill for Profile-03 with conditional item inclusion
---

## Gift Packing Skill for Profile-03

### Applicability Rules
- **c (Birthday card)**: Required if birthday is true (handled by reused skill)
- **e (Decorative ribbon)**: Required if gift_wrap is true (handled by reused skill)
- **f (Extra cushioning pad)**: Required if courier is true (handled by reused skill)
- **a (Tea) and b (Cookies)**: May depend on member status or first_order
- **x (Brand sticker)**: May depend on member status
- **y (Coaster)**: May depend on courier delivery

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: birthday=true, gift_wrap=true, courier=true | provides: conditional inclusion of c, e, f]
2. Use remaining calls to pack items based on other attributes (e.g., member, first_order) if applicable.
3. **Seal** only when the box contains exactly the required items (no extras).

### Unresolved Uncertainty
- **a and b**: May depend on member status or first_order, but no confirmed rules in R19.
- **x and y**: Could be required under specific conditions (e.g., member, courier), but no evidence in this trajectory.

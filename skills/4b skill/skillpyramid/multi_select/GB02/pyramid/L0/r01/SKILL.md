---
name: multi-select-gb02-r01
description: |
  Gift Box Packing Skill
---

```markdown
# Gift Box Packing Skill

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Required when `gift_wrap` is true.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `first_order` is true, include **a**.
   - If `gift_wrap` is true, include **b**, **e**, and **x**.
   - If `birthday` is true, include **c**.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **c (Birthday card)**: The recorded attempt (R01) failed because it was not included despite `birthday` being true. This suggests **c** is required when `birthday` is true, but the policy may also depend on `gift_wrap` or `member` status in other cases. No evidence contradicts this rule in this trajectory.
- **x (Brand sticker)**: Required when `gift_wrap` is true, but no other conditions are specified. Alternative explanations (e.g., `member` or `courier`) are not confirmed by this data.
```

---
name: multi-select-gb02-r01
description: |
  Gift Packing Skill for Profile-13
---

```markdown
# Gift Packing Skill for Profile-13

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Unresolved. Not included in this case despite `birthday` being true.
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Required when `gift_wrap` is true.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items based on the following rules:
   - If `first_order` is true, pack **a** and **b**.
   - If `gift_wrap` is true, pack **e** and **x**.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of **c (Birthday card)** is not determined by the recorded data. It may depend on additional attributes not considered here (e.g., `member` status). In this case, `member` is false, but the rule for `birthday` remains untested.
- The requirement for **c** could be conditional on both `birthday` and `gift_wrap` being false, but this is not confirmed by the evidence.
```

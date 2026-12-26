---
name: multi-select-gb02-r03
description: |
  Gift Packing Skill for Profile-11
---

```markdown
# Gift Packing Skill for Profile-11

## Applicability
- **a (Tea)**: Never required. Evidence rules out inclusion in this profile.
- **b (Cookies)**: Never required. Evidence rules out inclusion in this profile.
- **c (Birthday card)**: Required when `birthday` is true. Confirmed in R03.
- **d (Tasting sample)**: Never required. Packed in R03 but not rewarded, indicating it's unneeded.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true. Confirmed in R03.
- **f (Extra cushioning pad)**: Never required. No evidence of inclusion.
- **x (Brand sticker)**: Never required. No evidence of inclusion.
- **y (Coaster)**: Never required. No evidence of inclusion.

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Seal** the box only after confirming exactly the required items are present (no extras).

## Unresolved Uncertainty
- The role of `member` (true) or `first_order` (false) in this profile remains untested. No evidence links these attributes to item inclusion in this case.
- Whether `courier` (false) affects packing decisions is unconfirmed.
```

---
name: gb02-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence and the following rules.

## Required items
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.

## Excluded items
- **c (Birthday card)**: Excluded unless `birthday` is true and `gift_wrap` is false (unresolved due to conflicting evidence in R08/R11/R18/R20).
- **d (Tasting sample)**: Excluded (no consistent rule; R04/R11 show inclusion but no clear attribute link).
- **x (Brand sticker)**: Always excluded (R06/R08/R12 show 0 rewards for inclusion).
- **y (Coaster)**: Always excluded (R10/R12 show 0 rewards for inclusion).

## Notes
- **c (Birthday card)**: Inclusion is unresolved due to conflicting evidence. Reward data suggests it may be required when `birthday` is true and `gift_wrap` is false (R08/R11), but excluded in R18 (same attributes) and R20 (birthday=true, gift_wrap=true).
- **d (Tasting sample)**: Inclusion is unresolved; R04/R11 show it was packed with `first_order`=true but no reward confirmation.

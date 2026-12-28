---
name: gb08-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Rules
- **a (Tea)**: Required when member is true or first_order is true.
- **b (Cookies)**: Required when member is true or first_order is true.
- **c (Birthday card)**: Required when birthday is true and gift_wrap is false.
- **d (Tasting sample)**: Required when first_order is true.
- **e (Decorative ribbon)**: Required when birthday is true.
- **f (Extra cushioning pad)**: Required when courier is true.
- **x (Brand sticker)**: Required when member is true.
- **y (Coaster)**: Required when first_order is true.

## Exceptions
- **c (Birthday card)**: Excluded when gift_wrap is true, even if birthday is true (conflict in R06/R17/R18).
- **d (Tasting sample)**: Unresolved inclusion when first_order is true and gift_wrap is true (R09).
- **e (Decorative ribbon)**: Required when gift_wrap is true (R08/R16), but untested in other scenarios.

## Notes
- The policy is fixed, but conflicting observations (e.g., R06 vs. R17) suggest conditional dependencies not fully resolved.
- 'c' is required when birthday is true but not when gift_wrap is true, despite some exceptions.

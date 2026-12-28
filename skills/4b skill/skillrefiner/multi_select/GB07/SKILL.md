---
name: gb07-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Rules
- **a (Tea)**: Required when courier is true or first_order is true.
- **b (Cookies)**: Required when courier is true or first_order is true.
- **c (Birthday card)**: Required when birthday is true and gift_wrap is true.
- **d (Tasting sample)**: Required when courier is true and gift_wrap is false.
- **e (Decorative ribbon)**: Required when gift_wrap is true.
- **f (Extra cushioning pad)**: Required when courier is true.
- **x (Brand sticker)**: Required when member is true.
- **y (Coaster)**: Never required.

## Key Observations
- **R01**: Courier true includes a, b, d; gift_wrap false excludes e, x, y.
- **R02**: Gift_wrap true includes c, e; birthday true requires c.
- **R03**: Gift_wrap false excludes c; courier true includes f.
- **R06**: Member true requires x; courier true includes f.
- **R18**: First_order true requires a, b; courier true includes f.
- **R20**: Gift_wrap true includes e; courier true includes f.

## Conflicts Resolved
- **c (Birthday card)**: Required only when birthday and gift_wrap are true (R12, R16).
- **d (Tasting sample)**: Required only when courier is true and gift_wrap is false (R01, R10).
- **x (Brand sticker)**: Required when member is true (R06, R09).

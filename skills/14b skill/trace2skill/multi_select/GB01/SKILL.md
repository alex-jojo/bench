---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

### Exact Inclusion Conditions

Each item is required based on the following profile attributes:

- **a (Tea)**: Required for all orders (R06). Also required if `first_order=true` and `gift_wrap=true` (R07/R09).
- **b (Cookies)**: Required for all orders (R06). Also required if `first_order=true` and `gift_wrap=true` (R07/R09).
- **c (Birthday card)**: Required if `birthday=true` (R02). Excluded if `birthday=false` (R01).
- **d (Tasting sample)**: Required if `gift_wrap=true` or `birthday=true` (R07/R09).
- **e (Decorative ribbon)**: Required if `gift_wrap=true` (R01/R07).
- **f (Extra cushioning pad)**: Required if `courier=true` (R02) or `member=true` and `courier=true` (R01).
- **x (Brand sticker)**: Required if `member=true` and `first_order=false` (R01). Excluded if `courier=false` (R04) or `gift_wrap=true` and `birthday=false` (R01).
- **y (Coaster)**: Never required.

**Note**: For `first_order=true` and `member=true` profiles with `courier=true`, Brand sticker (x) is explicitly excluded unless `birthday=true`.

## Procedure

1. Verify order attributes (`birthday`, `first_order`, `courier`, `gift_wrap`, `member`).
2. Apply inclusion rules explicitly:
   - Include `a` and `b` for all orders (R06) or when `first_order=true` and `gift_wrap=true` (R07/R09).
   - Include `c` if `birthday=true` (R02).
   - Include `d` if `gift_wrap=true` or `birthday=true` (R07/R09).
   - Include `e` if `gift_wrap=true` (R01/R07).
   - Include `f` if `courier=true` (R02) or `member=true` and `courier=true` (R01).
   - Include `x` if `member=true` and `first_order=false` (R01), but exclude if `courier=false` (R04) or `gift_wrap=true` and `birthday=false` (R01).
3. Exclude items per rules (e.g., `y` is never included).
4. Seal the box only after all required items are packed with no extras.

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Apply these rules based on order attributes:
- **a (Tea)**: Required if `member`: true OR `gift_wrap`: true
- **b (Cookies)**: Required if `member`: true, **excluded** if `first_order`: true
- **c (Birthday card)**: Required if `birthday`: true
- **d (Tasting sample)**: Required if `birthday`: true OR `first_order`: true
- **e (Decorative ribbon)**: Required if `gift_wrap`: true
- **f (Extra cushioning pad)**: Required if `courier`: true
- **x (Brand sticker)**: Required if `member`: true
- **y (Coaster)**: Never required

## Procedure

1. Verify order attributes: `birthday`, `courier`, `first_order`, `member`, and `gift_wrap`.
2. Apply inclusion rules:
   - Pack **c** if `birthday`: true
   - Pack **e** if `gift_wrap`: true
   - Pack **d** if `birthday`: true OR `first_order`: true
   - Pack **a** if `member`: true OR `gift_wrap`: true
   - Pack **b** if `member`: true, **exclude** if `first_order`: true
   - Pack **f** if `courier`: true
   - Pack **x** if `member`: true
   - Exclude **y** under all conditions
3. Ensure no extraneous items are present
4. Seal the box only when all required items are included and no extras are present

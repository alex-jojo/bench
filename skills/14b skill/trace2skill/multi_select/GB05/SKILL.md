---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

## Item inclusion rules

### Conditional Item Inclusion

- **Tea (a)**: Never required based on error records (e.g., R12).
- **Cookies (b)**: Never required based on error records (e.g., R12).
- **Birthday card (c)**: Required when `birthday=true` (R12).
- **Tasting sample (d)**: Required when `first_order=true` (R20).
- **Decorative ribbon (e)**: Required when `gift_wrap=true` (R13) **or** `member=true` and `first_order=false` (R12).
- **Extra cushioning pad (f)**: Required when `courier=true` (R13).
- **Brand sticker (x)**: Never required (R12).
- **Coaster (y)**: Never required (R12).

### Courier-specific exclusion
- When `courier=true` and `birthday=false`, only include items explicitly required by gift_wrap (e.g., e if gift_wrap=true).

## Procedure

1. Verify order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. Apply inclusion rules:
   - Check for `birthday=true` (triggers c).
   - Check for `gift_wrap=true` (triggers e).
   - Check for `first_order=true` (triggers d).
   - Check for `courier=true` (triggers f).
3. Exclude items not explicitly justified (e.g., a, b, x, y are never required).
4. Validate box contents:
   - Ensure only required items are present (e.g., no a/b/x/y).
   - Confirm no extra copies.
   - Verify courier-specific exclusions (e.g., no a/b/x/y when courier=true and birthday=false).
5. Seal only when all rules are satisfied.

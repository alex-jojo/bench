# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Always required
- **b (Cookies)**: Always required
- **c (Birthday card)**: Required when `birthday` is true
- **d (Tasting sample)**: Required when `gift_wrap` is true
- **e (Decorative ribbon)**: Required when `gift_wrap` is true
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true or `courier` is true
- **x (Brand sticker)**: Required when `gift_wrap` is true
- **y (Coaster)**: Never required

*Note: Always verify final box contains exactly required items before sealing.*

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`
2. Apply inclusion rules:
   - Always include a (tea) and b (cookies)
   - Include c (card) if `birthday` is true
   - Include d (sample), e (ribbon), and x (sticker) if `gift_wrap` is true
   - Include f (pad) if `gift_wrap` or `courier` is true
   - Exclude y (coaster) entirely
3. Pack required items in any order
4. Seal only when box contains exactly required items and no extras

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

## Item Applicability Evidence
- **Birthday card (c)**: Required only when `birthday` is true (confirmed by success records).
- **Extra cushioning pad (f)**: Required for `gift_wrap` or `courier` (earned rewards in successful attempts).
- **Decorative ribbon (e)** and **Brand sticker (x)**: Required when `gift_wrap` is true (confirmed by success and error records).
- **Tea (a)** and **Cookies (b)**: Always required (consistent across all successful attempts).
- **Coaster (y)**: Never required (confirmed by error records).
- **Tasting sample (d)**: Required when `gift_wrap` is true (confirmed by success records).


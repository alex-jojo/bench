

## Required Item Rules
Evaluate each shelf item against the order's attributes using these rules:
- **Birthday card (c)**: Required if `birthday` is true.
- **Decorative ribbon (e)**: Required if `gift_wrap` is true.
- **Extra cushioning pad (f)**: Required if `courier` is true.
- **Tasting sample (d)**: Required if `first_order` is true.
- **Tea (a)** and **Cookies (b)**: Always required.
- **Brand sticker (x)**: Required if `member` is true and `first_order` is false.
- **Coaster (y)**: Never required.

## Sealing Protocol

Only call `seal()` when:
1. The box contains exactly one unit of every required item
2. No items are present that are not required by the order attributes
3. You have reserved the final call for sealing (do not use all 12 calls for packing)

### Packing Order
- The sequence of `pack()` calls is unrestricted as long as all required items are included exactly once before sealing.

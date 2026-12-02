

## Packing Policy Implementation

For each shelf item, determine inclusion based on these rules:
1. **Birthday card (c)**: Required if `birthday` is true
2. **Coaster (y)**: Required if `first_order` is true
3. **Brand sticker (x)**: Required if `member` is true and `courier` is true
4. **Extra cushioning pad (f)**: Required if `courier` is true
5. **Decorative ribbon (e)**: Required if `gift_wrap` is true
6. **Tasting sample (d)**: Required if `first_order` is false

Only pack items that meet their specific conditions. Never add items not explicitly required by the policy.

### Mandatory Items
- Always pack **Tea (a)** and **Cookies (b)** for every order

## Quantity Control
Include exactly one unit of each required item. Do not add duplicate items or items not specified by the packing policy.

## Sealing Protocol
Call seal() only when the box contains all required items (exactly once each) and no other items. Reserve one call for sealing after packing.

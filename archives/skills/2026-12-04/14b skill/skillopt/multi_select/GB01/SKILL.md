

## Packing Policy Rules

- **Birthday card (c)**: Include if `birthday` is true
- **Decorative ribbon (e)** and **Extra cushioning pad (f)**: Include if `gift_wrap` is true
- **Extra cushioning pad (f)**: Include if `courier` is true
- **Coaster (y)**: Include if `first_order` is true AND `courier` is false
- **Brand sticker (x)**: Include if `member` is true
- **Tasting sample (d)**: Never include
- **Tea (a)** and **Cookies (b)**: Always include

## Packing Policy Implementation
Evaluate each shelf item against the order's attributes (birthday, member, first_order, gift_wrap, courier) to determine inclusion. Only pack items required by the policy (e.g., gift_wrap=true requires ribbon/e, birthday=true requires card/c).

## Required Item Validation
Before sealing, cross-check the box contents against the policy's required items for the current order attributes. Ensure exactly one unit of every required item is present and no extraneous items are included.

## Sealing Protocol
Reserve the final call for sealing only after: (1) All required items are packed, (2) No unneeded items are present, (3) The box contains exactly one unit of each required item. Verify these conditions explicitly before calling seal().

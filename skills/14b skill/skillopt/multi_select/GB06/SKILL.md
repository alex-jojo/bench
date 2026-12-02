

## Packing Policy Rules

- **Item a (Tea)** is always required in every gift box.
- **Item c (Birthday card)** is required if `birthday` is true.
- **Item e (Decorative ribbon)** is required if `gift_wrap` is true.
- **Item f (Extra cushioning pad)** is required if `courier` is true.
- **Item y (Coaster)** is never required.
- **Item b (Cookies)** is required if `first_order` is true.
- **Item d (Tasting sample)** is required if `member` is true and `first_order` is false.
- **Item x (Brand sticker)** is required if `member` is true.

## Verification Protocol
Before sealing, verify:
1. All items in the box are explicitly required by the order's attributes.
2. Exactly one unit of each required item is present.
3. No items are included that are never required (e.g., y).

## Packing Constraints

- Only one unit of each required item is needed
- Items cannot be removed once packed
- Seal only when all required items are present

## Reward Optimization

- First successful pack of required items earns 1 point
- Avoid packing unneeded items to prevent 0-point actions
- Reserve final call for sealing the box

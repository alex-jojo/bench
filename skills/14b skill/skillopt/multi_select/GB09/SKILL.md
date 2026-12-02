

## Packing Policy Rules

Evaluate each shelf item against these conditions:
- **y (Coaster)**: Required if `gift_wrap` is true
- **c (Birthday card)**: Required if `birthday` is true
- **e (Decorative ribbon)**: Required if `gift_wrap` is true
- **f (Extra cushioning pad)**: Required if `courier` is true
- **x (Brand sticker)**: Required if `member` is true AND `first_order` is true
- **d (Tasting sample)**: Never required
- **a (Tea)**: Never required
- **b (Cookies)**: Never required

### Birthday Occasion Rule
- Include **Birthday card (c)** when the order's `birthday` attribute is true.

## Packing Strategy
- Pack each required item exactly once, in any order. The first successful pack of a required item earns 1 point.
- Avoid packing items that are not required by the current order attributes.
- Reserve the final tool call for sealing the box when all required items are included.

## Completion Protocol
- Seal the box only when it contains exactly one unit of every required item and no other items.
- The sealing action should be the final step, using one of the 12 allowed calls.

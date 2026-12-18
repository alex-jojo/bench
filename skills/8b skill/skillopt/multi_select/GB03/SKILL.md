

## Mandatory Items
- Always pack `a` (Tea) and `b` (Cookies) regardless of attributes.

## Conditional Items
- Pack `d` (Tasting sample) if `first_order` is true.
- Pack `c` (Birthday card) if `birthday` is true.
- Pack `f` (Extra cushioning pad) if `gift_wrap` is true or `courier` is true.
- Pack `e` (Decorative ribbon) if `gift_wrap` is true or `courier` is false.

## Exclusions
- `y` (Coaster) and `x` (Brand sticker) are never required.

## Sealing Condition
- Seal only when box contains exactly the required items defined by the above rules and no others

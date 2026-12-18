

## Required Items

- **Always required**: `a` (Tea), `b` (Cookies)
- **If gift_wrap is true**: `e` (Decorative ribbon), `x` (Brand sticker)
- **If courier is true and gift_wrap is false**: `d` (Tasting sample)
- **If birthday is true and gift_wrap is true**: `c` (Birthday card)
- **If courier is true**: `f` (Extra cushioning pad)
- **If member is true**: `y` (Coaster)

## Validation Rules

- **Missing Required Item**: Task fails if any item required by attribute combinations is omitted.
- **Extra Item**: Task fails if any item not required by attribute combinations is included.

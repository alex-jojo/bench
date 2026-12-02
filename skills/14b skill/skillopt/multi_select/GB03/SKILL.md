

## Packing Policy Rules

- **Birthday card (c)**: Required if `birthday` is true.
- **Decorative ribbon (e)**: Required if `gift_wrap` is true.
- **Extra cushioning pad (f)**: Required if `courier` is true.
- **Brand sticker (x)**: Required if `member` is true.
- **Tasting sample (d)**: Required if `first_order` is true.
- **Cookies (b)**: Always required.
- **Tea (a)**: Always required.
- **Coaster (y)**: Never required.
- **Other items**: Only include if explicitly required by 1-2 attributes per policy.

### Execution Strategy
- Pack required items in any order, ensuring each is included exactly once
- Seal the box only after all required items are added and no extraneous items are present

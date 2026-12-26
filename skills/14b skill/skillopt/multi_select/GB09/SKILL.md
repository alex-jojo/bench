

## Packing Rules

- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required if `birthday` is true **and** `first_order` is true.
- **d (Tasting sample)**: Required if `member` is true **or** `first_order` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true **and** `courier` is false.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Sealing Conditions

Call `seal()` only when the box contains exactly one unit of every required item and no other items. Required items are determined by:
- Always include **a (Tea)** and **b (Cookies)**.
- Include **c (Birthday card)** if `birthday=true` **and** `first_order=true`.
- Include **d (Tasting sample)** if `member=true` **or** `first_order=true`.
- Include **e (Decorative ribbon)** if `gift_wrap=true` **and** `courier=false`.
- Include **f (Extra cushioning pad)** if `courier=true`.
- Never include **x, y** under any conditions.

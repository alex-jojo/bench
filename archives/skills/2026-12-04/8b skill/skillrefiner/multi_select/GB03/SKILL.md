gb03-policy

## Applicability rules

- If birthday is true → pack c (Birthday card)
- If gift_wrap is true → pack e (Decorative ribbon), d (Tasting sample), a (Tea), b (Cookies)
- If first_order is true → pack a (Tea), b (Cookies), f (Extra cushioning pad)
- Never pack x (Brand sticker) or y (Coaster) unless gift_wrap is true

## Procedure

Apply the above rules to determine required items. Use pack() for required items and seal() when all required items are included exactly once and no others are present.
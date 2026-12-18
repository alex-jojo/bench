

## Required Items
- Always pack `a` (Tea) and `b` (Cookies)
- If `birthday` is true: pack `c` (Birthday card)
- If `gift_wrap` is true: pack `x` (Brand sticker) and `e` (Decorative ribbon)
- If `first_order` is true: pack `d` (Tasting sample) and `f` (Extra cushioning pad)
- If `courier` is true: pack `f` (Extra cushioning pad)

## State Transitions
- Seal only when box contains exactly `a`, `b`, `x`, and `e` (if `gift_wrap` is true)
- Seal only when box contains exactly `a`, `b`, `d`, and `f` (if `first_order` is true)
- Seal only when box contains exactly `a`, `b`, and `f` (if `courier` is true)
- Seal only when box contains exactly `a`, `b`, `c`, `x`, `e`, and `d` (if `birthday` and `first_order` are true)

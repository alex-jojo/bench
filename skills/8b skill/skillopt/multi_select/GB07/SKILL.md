

## Required Items

- **Always required**: `a` (Tea), `b` (Cookies)
- **Conditional requirements**:
  - `c` (Birthday card) if `birthday` is true AND `member` is true
  - `d` (Tasting sample) if `courier` is true OR (`gift_wrap` is false AND `member` is true)
  - `e` (Decorative ribbon) if `gift_wrap` is true
  - `f` (Extra cushioning pad) if `courier` is true OR `member` is true OR `first_order` is true
  - `y` (Coaster) if `first_order` is true
  - `x` (Brand sticker) if `gift_wrap` is true AND `courier` is true

## Packing Policy

1. **Always include** `a` (Tea) and `b` (Cookies) regardless of attributes.
2. **Include** `c` (Birthday card) only when `birthday` and `member` are both true.
3. **Include** `d` (Tasting sample) if `courier` is true, or if `gift_wrap` is false and `member` is true.
4. **Include** `e` (Decorative ribbon) only when `gift_wrap` is true.
5. **Include** `f` (Extra cushioning pad) if `courier`, `member`, or `first_order` is true.
6. **Include** `y` (Coaster) only when `first_order` is true.
7. **Include** `x` (Brand sticker) only when `gift_wrap` and `courier` are both true.

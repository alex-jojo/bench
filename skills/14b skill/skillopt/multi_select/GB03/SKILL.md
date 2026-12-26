

**Packing Rules**

- **Always required**: `a` (Tea), `b` (Cookies), `d` (Tasting sample)
- **Required if**:
  - `birthday` is true → `c` (Birthday card)
  - `gift_wrap` is true → `e` (Decorative ribbon)
- **Never required**: `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)

## State Transitions
- **seal()** is valid only when the box contains exactly: [a, b, d] + [c if birthday] + [e if gift_wrap], with no other items.

**Dependency Rules**
- `pack(a)` and `pack(b)` must be called before sealing
- `pack(c)` is required when `birthday` is true
- `pack(e)` is required when `gift_wrap` is true
- `seal()` must be called after all required items are packed (order-independent)



**Required Items by Order Attributes**
- `a` (Tea) and `b` (Cookies) are always required.
- `c` (Birthday card) is required when `birthday` is true.
- `d` (Tasting sample) is required when `first_order` and `gift_wrap` are both true.
- `e` (Decorative ribbon) is required when `gift_wrap` is true.
- `f` (Extra cushioning pad) is required when `courier` and `member` are both true.
- `x` (Brand sticker) and `y` (Coaster) are required when `member` and `first_order` are both true.

**Sealing Policy**
Sealing succeeds only if the box contains exactly one unit of every item required by the order attributes and no other items. Required items: [a, b] + [c if birthday] + [d if first_order && gift_wrap] + [e if gift_wrap] + [f if courier && member] + [x and y if member && first_order]. Missing any required item or including extras (e.g., `d` without gift_wrap) results in task failure.

**Selection Constraints**
- Only include items explicitly required by the above rules.
- No item may be added unless its inclusion is mandated by one of the five attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`).
- `x` and `y` may both be required simultaneously under compound conditions.

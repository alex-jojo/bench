

**Mandatory Items**
- `pack(a)` (Tea) is required in all cases.
- `pack(b)` (Cookies) is required in all cases.

**Conditional Items**
- `pack(c)` (Birthday card) is required if `birthday` is true.
- `pack(d)` (Tasting sample) is required if `courier` is false **or** `first_order` is true.
- `pack(e)` (Decorative ribbon) is required if `gift_wrap` is true.
- `pack(f)` (Extra cushioning pad) is required if `courier` is true **and** `gift_wrap` is false.
- `pack(x)` (Brand sticker) is required if `member` is true.

**Excluded Items**
- `y` (Coaster) is never required.

**Sealing Rule**
Call `seal()` when the box contains exactly one unit of all required items (a, b, and any conditionally required items) with no extras.

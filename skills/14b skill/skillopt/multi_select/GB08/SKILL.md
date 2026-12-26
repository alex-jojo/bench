

**Core Mandatory Items**
- `a` (Tea): Always required
- `b` (Cookies): Always required

**Conditional Inclusions**
- `e` (Decorative ribbon): Required if `gift_wrap == true`
- `f` (Extra cushioning pad): Required if `gift_wrap == false`
- `c` (Birthday card): Required if `birthday == true` AND `first_order == false`
- `d` (Tasting sample): Required if `first_order == false`

**Universal Exclusions**
- `x` (Brand sticker): Never required
- `y` (Coaster): Never required

**Validation Rule**
- `seal()` is valid only when box contains exactly: [a, b] + [e if gift_wrap] + [f if not gift_wrap] + [c if (birthday and not first_order)] + [d if not first_order], with no duplicates or extra items

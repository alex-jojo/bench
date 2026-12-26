

**Required Items by Attribute**
- `c` (Birthday card) must be packed if `birthday` is true. Omitting it results in task failure.
- `e` (Decorative ribbon) must be packed if `gift_wrap` is true. Omitting it results in task failure.
- `f` (Extra cushioning pad) must be packed if `courier` is true.
- `b` (Cookies) must be packed if `member` is true.
- `d` (Tasting sample) must be packed if `first_order` is true AND `gift_wrap` is false.
- `a` (Tea) must be packed if `courier` is true.

**Excluded Items**
- `x` (Brand sticker), `y` (Coaster), and `c` (Birthday card) must never be included when `birthday` is false. Including them results in task failure.

**Validation Rules**
- The box must contain exactly one unit of each required item and no other items. Extra or missing items result in task failure.
- Including `x` or `y` always results in task failure, regardless of other conditions.

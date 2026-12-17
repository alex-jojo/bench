

## Required Items
- **Always pack**: `a` (Tea) and `b` (Cookies)
- **If birthday is true**: Pack `c` (Birthday card)
- **If courier is true**: Pack `f` (Extra cushioning pad); otherwise, pack `d` (Tasting sample)
- **If gift_wrap is true**: Pack `e` (Decorative ribbon). If `member` is also true, pack `x` (Brand sticker)

## Validation
- Box must contain exactly one unit of every required item and no other items.

## Note: Overlapping conditions (e.g., member and first_order both requiring a/b) are allowed, but the final box must contain only required items.

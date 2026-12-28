---
name: gb10-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Rules
- When `birthday` is true, pack `c` (Birthday card).
- When `gift_wrap` is true or `courier` is true, pack `f` (Extra cushioning pad).
- When `member` is true, `first_order` is true, or `courier` is true, pack `a` (Tea) and `b` (Cookies).
- When `gift_wrap` is true, pack `e` (Decorative ribbon).
- When `courier` is true, pack `d` (Tasting sample).
- `x` (Brand sticker) and `y` (Coaster) are never packed.

## Policy
Items are packed based on the above conditions. The box is sealed only when it contains exactly the required items.

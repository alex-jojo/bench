---
name: gb06-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Rules
- If `birthday` is true, pack `c` (Birthday card).
- If `gift_wrap` is true, pack `e` (Decorative ribbon), `a` (Tea), `b` (Cookies), and `d` (Tasting sample).
- If `courier` is true, pack `f` (Extra cushioning pad) and `d` (Tasting sample).
- If `first_order` is true, pack `a` (Tea) and `b` (Cookies).
- If `member` is true, pack `x` (Brand sticker).

## Notes
- `d` (Tasting sample) is untested for required status under mixed conditions (e.g., `courier` true and `gift_wrap` false).
- `y` (Coaster) is untested and not required under any observed conditions.
- `c` (Birthday card) is required only when `birthday` is true, not when `gift_wrap` is true.
- `a` (Tea) is required when `first_order` is true or `gift_wrap` is true.
- `b` (Cookies) is required only when `gift_wrap` is true.

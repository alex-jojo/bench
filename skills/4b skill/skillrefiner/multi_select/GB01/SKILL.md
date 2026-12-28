---
name: gb01-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- When `birthday` is true, pack `c` (Birthday card).
- When `gift_wrap` is true, pack `e` (Decorative ribbon), `f` (Extra cushioning pad), and `d` (Tasting sample).
- When `courier` is true, pack `f` (Extra cushioning pad).
- When `first_order` is true, pack `a` (Tea) and `b` (Cookies).

## Exceptions
- `x` (Brand sticker) is not required under any observed conditions.
- `y` (Coaster) is not required under any observed conditions.

## Notes
- The sealed box must contain exactly one unit of each required item and no others.
- Items not explicitly required by the above rules are excluded.

# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box when all required items are confirmed.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine if it is required.
2. Pack one unit of each required item.
3. Seal the box only after confirming the box contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **Tea (a)**: Required when `member` is true (current profile: true).
- **Cookies (b)**: Required when `member` is true (current profile: true).
- **Birthday card (c)**: Required when `birthday` is true (current profile: true).
- **Brand sticker (x)**: Required when `member` is true (current profile: true).
- **Tasting sample (d)**: Not required (courier is false).
- **Extra cushioning pad (f)**: Not required (courier is false).
- **Decorative ribbon (e)**: Not required (gift_wrap is false).
- **Coaster (y)**: Not required (courier is false).

## Execution Checklist
- **Pack** `a` (Tea) if `member` is true.
- **Pack** `b` (Cookies) if `member` is true.
- **Pack** `c` (Birthday card) if `birthday` is true.
- **Pack** `x` (Brand sticker) if `member` is true.
- **Seal** the box only after confirming the box contains exactly one unit of each required item (`a`, `b`, `c`, `x`) and no other items.

## Cautions
- This skill assumes the fixed packing policy outlined in the attribute-driven-gift-packing-policy.
- If the environment feedback indicates additional required items (e.g., `e` or `y`), the agent must adjust the packing strategy accordingly.
- The sealed box must contain exactly one unit of each required item and no extras. Extra packs or premature sealing will result in task failure.
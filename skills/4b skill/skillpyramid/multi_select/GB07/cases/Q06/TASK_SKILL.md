# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: member, courier, gift_wrap, birthday. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. Evaluate order attributes (member, gift_wrap) to determine required items.
2. Pack exactly one unit of each required item using `pack(item)` commands.
3. Seal the box only when the box contains exactly one unit of each required item.

## Retrieved Lessons
- Member status (true) requires packing Tea (a) and Cookies (b).
- Gift wrapping (true) requires packing Decorative ribbon (e) and Coaster (y).
- Birthday (false) and courier (false) do not add additional items.
- No item is removed after packing; sealing is only allowed when the box is correctly filled.

## Execution Checklist
- [ ] Pack Tea (a) if member is true.
- [ ] Pack Cookies (b) if member is true.
- [ ] Pack Decorative ribbon (e) if gift_wrap is true.
- [ ] Pack Coaster (y) if gift_wrap is true.
- [ ] Do not pack Birthday card (c), Tasting sample (d), Extra cushioning pad (f), or Brand sticker (x) in this case.
- [ ] Call `seal()` only after confirming the box contains exactly one unit of each required item (a, b, e, y).

## Cautions
- Avoid overpacking; ensure sealing only when the box contains exactly one unit of each required item.
- Do not include unneeded items or extra copies.
- Current observations and environment feedback always override this skill.
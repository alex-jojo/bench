# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: member, courier, gift_wrap, birthday. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes (birthday, courier, first_order, gift_wrap, member) to determine if it is required.
2. Pack exactly one unit of each required item using the `pack(item)` tool.
3. Seal the box after all required items are packed using the `seal()` tool.

## Retrieved Lessons
- Member status (true) requires packing Tea (a) and Cookies (b).
- Courier delivery (true) requires packing Tasting sample (d) and Extra cushioning pad (f).
- Gift wrapping (true) requires packing Decorative ribbon (e) and Coaster (y).
- Birthday occasion (true) requires packing Birthday card (c).
- Member and courier combined (both true) requires packing Brand sticker (x).

## Execution Checklist
- [ ] Confirm order attributes: birthday=true, courier=true, gift_wrap=true, member=true.
- [ ] Pack Tea (a) if member is true.
- [ ] Pack Cookies (b) if member is true.
- [ ] Pack Tasting sample (d) if courier is true.
- [ ] Pack Extra cushioning pad (f) if courier is true.
- [ ] Pack Decorative ribbon (e) if gift_wrap is true.
- [ ] Pack Coaster (y) if gift_wrap is true.
- [ ] Pack Birthday card (c) if birthday is true.
- [ ] Pack Brand sticker (x) if member and courier are both true.
- [ ] Ensure box contains exactly one unit of each required item (a, b, d, f, e, y, c, x).
- [ ] Call `seal()` only after all required items are packed and no extras are included.

## Cautions
- Items may be required by up to two attributes; ensure no item is packed more than once.
- Courier delivery may require specific items like cushioning pads or coasters.
- Sealing is only allowed when the box contains exactly one unit of each required item.
- First_order is not directly relevant to this policy but may influence other aspects of the order.
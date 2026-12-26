# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs and seals a gift box according to order attributes, using the fixed packing policy to determine required shelf items.

## Possible Strategies
Evaluate each shelf item against the order attributes (birthday, member, first_order, gift_wrap, courier) to determine inclusion. Pack exactly one unit of each required item and seal when complete.

## Retrieved Lessons
- Always pack `a` (Tea) and `b` (Cookies) when `member` is true and `first_order` is true (from multi-select-gb08-r06).
- Pack `c` (Birthday card) when `birthday` is true (from multi-select-gb08-r10).
- Pack `e` (Decorative ribbon) when `gift_wrap` is true (from multi-select-gb08-r06).
- Pack `f` (Extra cushioning pad) when `courier` is true (from multi-select-gb08-r11).
- Pack `x` (Brand sticker) when `gift_wrap` is true (from multi-select-gb08-r13).

## Execution Checklist
1. Check order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false.
2. Determine required items:
   - `a` (Tea): Not required (no attributes true).
   - `b` (Cookies): Not required (no attributes true).
   - `c` (Birthday card): Not required (birthday=false).
   - `d` (Tasting sample): Not required (no attributes true).
   - `e` (Decorative ribbon): Not required (gift_wrap=false).
   - `f` (Extra cushioning pad): Not required (courier=false).
   - `x` (Brand sticker): Not required (gift_wrap=false).
   - `y` (Coaster): Not required (no attributes true).
3. Pack exactly one unit of each required item (none in this case).
4. Seal the box when it contains exactly one unit of each required item and no other items.

## Cautions
- Assumes fixed policy; may need adjustment for special cases not covered by attributes.
- If no items are required, the box remains empty and must be sealed.
- Always verify that the box contains exactly one unit of each required item before sealing.
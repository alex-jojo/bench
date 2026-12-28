# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, member, first_order, gift_wrap, courier) and seal the box when complete.

## Possible Strategies
1. Check if gift_wrap is true - include decorative ribbon (e) and extra cushioning pad (f).
2. Check if member is true - include brand sticker (x).
3. Check if courier is true - include coaster (y) for proper sealing.
4. Exclude birthday card (c) since birthday is false.
5. Check if first_order is true - include tea (a), cookies (b), and tasting sample (d). Since first_order is false, these are not required.

## Retrieved Lessons
- Gift wrap (true) requires ribbon (e) and cushioning pad (f).
- Member status (true) requires brand sticker (x).
- Courier delivery (true) requires coaster (y) for proper sealing.
- Birthday card (c) is not required since birthday is false.
- First_order is false, so tea (a), cookies (b), and tasting sample (d) are not required.

## Execution Checklist
- [ ] Pack decorative ribbon (e) if gift_wrap is true
- [ ] Pack extra cushioning pad (f) if gift_wrap is true
- [ ] Pack brand sticker (x) if member is true
- [ ] Pack coaster (y) if courier is true
- [ ] Seal the box when all required items are packed once

## Cautions
- Only pack items explicitly required by the fixed packing policy.
- Do not add extra items beyond those required by the attributes.
- Ensure exactly one unit of each required item is packed.
- Current observations and environment feedback always override this skill.
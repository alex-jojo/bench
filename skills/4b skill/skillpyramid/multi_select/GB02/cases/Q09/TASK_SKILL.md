# Gift Box Packing Policy for Birthday, Gift Wrap, First Order, Member, and Courier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items based on order attributes (birthday, gift wrap, first order, member, courier) and seal the box.

## Possible Strategies
1. Identify required items based on the five attributes (birthday, gift wrap, first order, member, courier).
2. Pack one unit of each required item.
3. Seal the box when it contains exactly one unit of each required item.

## Retrieved Lessons
- Birthday (true) requires a "Birthday card" (item c).
- Gift wrap (true) requires a "Decorative ribbon" (item e) and "Extra cushioning pad" (item f).
- Member (true) and courier (true) require a "Brand sticker" (item x) and "Coaster" (item y).
- First order (true) and gift wrap (true) require "Tea" (item a) and "Cookies" (item b).

## Execution Checklist
- Check if "Birthday card" (c) is required due to birthday being true.
- Check if "Decorative ribbon" (e) and "Extra cushioning pad" (f) are required due to gift wrap being true.
- Check if "Brand sticker" (x) and "Coaster" (y) are required due to member and courier being true.
- Check if "Tea" (a) and "Cookies" (b) are required due to first order and gift wrap being true.
- Pack each required item once using `pack(item)`.
- Seal the box using `seal()` after confirming exactly one unit of each required item is present.

## Cautions
- Do not pack items not required by the attributes.
- Ensure the box contains only required items and exactly one unit of each.
- Only call `seal()` when the box meets the criteria.
- Current observations and environment feedback always override this skill.
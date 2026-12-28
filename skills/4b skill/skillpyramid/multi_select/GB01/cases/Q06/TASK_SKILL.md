# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required item for a member order with gift wrap, then seal the box.

## Possible Strategies
1. Identify required items based on member status and gift wrap attributes.
2. Pack each required item once.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **Member status (true)** requires Tea (a) and Cookies (b) as per multi-select-gb01-r03.
- **Gift wrap (true)** requires Decorative ribbon (e) as per multi-select-gb01-r09.
- **First_order (false)** and **courier (false)** do not influence required items in this profile.

## Execution Checklist
- **Pack** `a` (Tea) if member is true.
- **Pack** `b` (Cookies) if member is true and first_order is false.
- **Pack** `e` (Decorative ribbon) if gift_wrap is true.
- **Seal** the box only after confirming exactly one unit of each required item (a, b, e) is present and no other items are included.

## Cautions
- Avoid packing unrequired items like `c` (Birthday card), `d` (Tasting sample), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by other attributes.
- Verify that all required items are packed once and no extra copies are added.
- Ensure sealing occurs only after the box contains exactly the required items and no others.
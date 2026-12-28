# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for this order and seal the box. The policy is based on order attributes and gift wrapping status.

## Possible Strategies
1. Check each shelf item against order attributes (birthday, member, first_order, courier) and gift_wrap status.
2. Use the fixed packing policy to determine which items are required.
3. Pack one unit of each required item and seal the box.

## Retrieved Lessons
- Gift wrapping (true) requires decorative ribbon (e) and extra cushioning pad (f).
- Courier delivery (false) does not require cushioning.
- Birthday occasion (false) excludes birthday card (c).
- Member status (false) excludes brand sticker (x).
- First order (false) does not require additional items.

## Execution Checklist
- Check order attributes: birthday=false, member=false, first_order=false, gift_wrap=true, courier=false.
- Required items: decorative ribbon (e) for gift wrapping, extra cushioning pad (f) for packaging.
- Pack one unit of each required item.
- Seal the box when exactly one unit of each required item is present.

## Cautions
- Only pack items required by the fixed policy.
- Do not assume items are required beyond attribute combinations.
- Current observations override policy assumptions.
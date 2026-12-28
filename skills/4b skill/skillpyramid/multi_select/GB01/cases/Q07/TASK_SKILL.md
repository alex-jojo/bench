# Gift Box Packing for Courier with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for courier delivery with gift wrap, based on order attributes.

## Possible Strategies
1. Identify required items based on the current order attributes (courier and gift_wrap).
2. Pack each required item once.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **d (Tasting sample)**: Required for courier delivery (r11).
- **e (Decorative ribbon)**: Required for gift wrap (r09).
- **Policy**: Items are required based on order attributes, not names alone.

## Execution Checklist
1. **Pack** `d` (Tasting sample) as it is required for courier delivery.
2. **Pack** `e` (Decorative ribbon) as it is required for gift wrap.
3. **Seal** the box only after confirming exactly one unit of each required item is present.

## Cautions
- Policy may differ from expectations; do not assume items are required based on names alone.
- Current observations and environment feedback always override this skill.
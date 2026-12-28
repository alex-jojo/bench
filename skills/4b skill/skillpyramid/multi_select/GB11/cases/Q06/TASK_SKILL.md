# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for a member with gift wrap enabled, based on order attributes.

## Possible Strategies
1. Identify required items based on member status and gift wrap attributes.
2. Pack one unit of each required item.
3. Seal the box after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **member is true** requires cookies (b).
- **gift_wrap is true** requires decorative ribbon (e).
- **first_order is false** and **courier is false** exclude other items.

## Execution Checklist
- **Check attributes**: member is true, gift_wrap is true, first_order is false, courier is false.
- **Pack cookies (b)**: Required when member is true.
- **Pack decorative ribbon (e)**: Required when gift_wrap is true.
- **Seal** the box after packing exactly one unit of each required item.

## Cautions
- Ensure no extra items are packed.
- Confirm attributes match required items.
- Only seal when the box contains exactly one unit of each required item and no others.
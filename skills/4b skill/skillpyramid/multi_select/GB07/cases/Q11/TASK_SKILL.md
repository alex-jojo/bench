# Gift Packing for Member with Gift Wrap and Courier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required item for a member order with gift wrap and courier delivery.

## Possible Strategies
1. Identify items required by member status, gift wrap, and courier delivery.
2. Pack one unit of each required item.
3. Seal the box when exactly one unit of each required item is present.

## Retrieved Lessons
- Items required for courier delivery (e.g., cushioning pads).
- Items required for gift wrapping (e.g., decorative ribbons).
- Items related to member status (e.g., brand stickers).

## Execution Checklist
- Check if member is true (current profile: true).
- Check if gift_wrap is true (current profile: true).
- Check if courier is true (current profile: true).
- Pack decorative ribbon (e) for gift wrapping.
- Pack extra cushioning pad (f) for courier delivery.
- Pack brand sticker (x) for member status.
- Pack tasting sample (d) for gift wrap and courier combination.
- Seal the box when exactly one unit of each required item is present.

## Cautions
- Only pack items required by the combination of member, gift wrap, and courier attributes.
- Avoid over-packing based on single attributes.
- Ensure the box contains exactly one unit of each required item before sealing.
Current observations and environment feedback always override this skill.
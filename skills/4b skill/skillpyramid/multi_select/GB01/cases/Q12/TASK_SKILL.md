# Gift Box Packing with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift box when gift wrapping is requested. The packing must align with the fixed policy based on order attributes.

## Possible Strategies
1. Identify required items based on the gift_wrap attribute and other order attributes.
2. Pack one unit of each required item.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **multi-select-gb01-r09**: When gift_wrap is true, decorative ribbon (e) is required.
- **multi-select-gb01-r05**: When gift_wrap is true, decorative ribbon (e) and extra cushioning pad (f) are required, but courier delivery (false) may exclude f.

## Execution Checklist
- **Check order attributes**: gift_wrap is true, others are false.
- **Pack decorative ribbon (e)**: Required for gift_wrap.
- **Do not pack other items**: No other attributes (birthday, member, first_order, courier) are true to justify additional items.
- **Seal the box**: After confirming exactly one unit of e is packed.

## Cautions
- Ensure only required items are packed. Do not add extra items or miss required items.
- Verify that the sealed box contains exactly one unit of each required item and no others.
- Current observations and environment feedback always override this skill.
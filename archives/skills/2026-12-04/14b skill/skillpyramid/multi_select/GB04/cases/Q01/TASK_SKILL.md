# Gift Box Packing for No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the store's fixed packing policy when no order attributes (birthday, member, first_order, gift_wrap, courier) are active. Only items required unconditionally should be included.

## Possible Strategies
Evaluate each shelf item against the packing policy. Since no attributes are active, only items required unconditionally should be included. Seal the box when all required items are present.

## Retrieved Lessons
- **multi-select-gb04-r08**: Birthday card inclusion logic shows conditional items are not required when their triggering attributes are false.
- **multi-select-gb04-r11**: Attribute-based item evaluation confirms no items are required when all attributes are false.
- **multi-select-gb04-r15**: Unconditional item requirements are not present in the policy when no attributes are active.

## Execution Checklist
1. Evaluate each shelf item against the packing policy, considering that no attributes are active.
2. Pack exactly one unit of each item required unconditionally (none expected in this scenario).
3. Seal the box when all required items are included (the box should remain empty).

## Cautions
- No attributes are active, so conditional items (like birthday cards, gift wrap, etc.) are not required.
- Verify that no default items are assumed unless explicitly required by the policy.
- Ensure the box is sealed only when all required items are present (which may be none in this case).

Current observations and environment feedback always override this skill.
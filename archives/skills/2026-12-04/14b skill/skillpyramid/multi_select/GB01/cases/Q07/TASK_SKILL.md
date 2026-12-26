# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to store policy using attribute-based rules for courier delivery and gift wrapping.

## Possible Strategies
Use core packing rules for gift_wrap and courier attributes, then verify required items and seal the box.

## Retrieved Lessons
- core-packing-rules: Provides shared rules for gift-wrap (item e) and courier (item f) attributes
- multi-select-gb01-r15: Implements gift box packing with profile-specific logic for courier deliveries
- multi-select-gb01-r20: Handles profile-specific rules for courier deliveries (though not directly applicable here)

## Execution Checklist
1. Confirm gift_wrap is true (add item e: Decorative ribbon)
2. Confirm courier is true (add item f: Extra cushioning pad)
3. Verify no other attributes (birthday, first_order, member) require additional items
4. Pack exactly one unit of items e and f
5. Seal the box when all required items are packed

## Cautions
- Must avoid adding items not required by current attributes
- Must not exceed one unit per required item
- Must reserve one call for sealing
- Courier delivery requires item f regardless of other attributes
- Gift wrapping requires item e regardless of other attributes

Current observations and environment feedback always override this skill.
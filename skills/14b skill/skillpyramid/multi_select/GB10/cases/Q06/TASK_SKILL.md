# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes, using a reusable policy for item selection.

## Possible Strategies
Use the conditional-item-inclusion policy to determine required items based on the current order's attributes (gift_wrap: true, member: true). Pack each required item once and seal the box when all required items are packed.

## Retrieved Lessons
- conditional-item-inclusion: Determines item inclusion based on order attributes (birthday, courier, gift_wrap, first_order)
- multi-select-gb10-r16: Acknowledges unresolved questions about untested attributes (e.g., member status)

## Execution Checklist
1. Evaluate order attributes: gift_wrap is true, member is true, birthday is false, first_order is false, courier is false.
2. Apply conditional rules:
   - gift_wrap: true → include item e (Decorative ribbon)
   - No other attributes trigger inclusion (birthday, courier, first_order are false)
   - Member status not explicitly tied to item inclusion in current rules
3. Pack item e once using `pack("e")`
4. Seal the box with `seal()` after confirming exactly one unit of required item is present

## Cautions
- Do not assume item requirements based on names alone (e.g., "Brand sticker" not required unless explicitly triggered)
- Follow strict conditional rules from conditional-item-inclusion; member status not currently tied to item inclusion
- Verify attributes match exactly with order profile (current profile: gift wrap, member)

Current observations and environment feedback always override this skill.
# Gift Box Conditional Pack

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes, focusing on gift wrap requirements.

## Possible Strategies
Evaluate order attributes using the conditional-item-inclusion policy, pack required items, and seal the box when all required items are included.

## Retrieved Lessons
- conditional-item-inclusion: Use order attributes to determine item inclusion by checking birthday, courier, gift_wrap, and first_order flags.
- multi-select-gb10-r13: Apply profile-specific packing rules for gift wrap by including decorative ribbon when gift_wrap is true.
- multi-select-gb10-r14: Consider conditional inclusion based on gift_wrap status, which requires decorative ribbon (item e).

## Execution Checklist
1. Check order attributes: gift_wrap is true, so include item e (Decorative ribbon).
2. Verify no other attributes (birthday, courier, first_order) require additional items.
3. Pack item e exactly once using `pack("e")`.
4. Seal the box using `seal()` after confirming only item e is present.

## Cautions
Do not assume item requirements based on item names alone; follow the fixed policy strictly. Avoid adding items not explicitly required by the policy. Ensure exactly one unit of each required item is packed.

Current observations and environment feedback always override this skill.
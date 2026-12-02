# Gift Box Packing Conditional Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box according to the fixed packing policy.

## Possible Strategies
1. Evaluate order attributes (birthday, gift_wrap, etc.) to determine required items
2. Pack one unit of each required item using `pack(item)`
3. Seal the box when it contains exactly the required items

## Retrieved Lessons
- **conditional-item-inclusion**: Items are included based on attribute conditions. With all attributes false, no items are required.
- **multi-select-gb10-r16**: Gift wrapping conditions are not triggered since gift_wrap is false.
- **multi-select-gb10-r18**: Profile-specific rules do not apply as no attributes are true.

## Execution Checklist
- **Check order attributes**: All attributes (birthday, gift_wrap, courier, first_order, member) are false.
- **Determine required items**: No conditions are met, so no items are required.
- **Pack items**: No items need to be packed.
- **Seal box**: Call `seal()` when the box contains exactly the required items (none in this case).

## Cautions
- No items are required when all attributes are false. The box should be sealed empty.
- Ensure no pack calls are made since no items are required.
- Sealing is only allowed when the box contains exactly the required items (which is none here).

Current observations and environment feedback always override this skill.
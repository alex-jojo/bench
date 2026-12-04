# Gift Box Packing for No-Flags Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing for orders where all attributes (birthday, member, first_order, gift_wrap, courier) are false

## Possible Strategies
Based on retrieved skills, when no order attributes are active:
1. Identify items required by default policy
2. Pack exactly one unit of each required item
3. Seal box without extra items

## Retrieved Lessons
- From multi-select-gb09-r16: When all order attributes are false (birthday=false, member=false, gift_wrap=false, courier=false), only items a (Tea) and b (Cookies) are required if first_order is true. Since first_order is false in this profile, these items are not required.
- From multi-select-gb09-r18: Items a and b are conditionally required based on first_order status. When first_order is false, they are not required.
- From multi-select-gb09-r06: Sealing must occur only after confirming all required items are included. In this case, no items are required.

## Execution Checklist
1. Confirm all order attributes are false (birthday=false, member=false, first_order=false, gift_wrap=false, courier=false)
2. Check if any items are required by default policy (none are required in this profile)
3. Ensure box contains exactly one unit of every required item (no items required)
4. Avoid packing any unneeded items (c, d, e, f, x, y)
5. Call seal() when box is empty and no items are required

## Cautions
- Must avoid adding items required only under active flags
- Ensure exactly one unit per required item (but none are required here)
- Verify sealing is done last after confirming no items are needed
- This profile has no required items, so empty box is correct

Current observations and environment feedback always override this skill.
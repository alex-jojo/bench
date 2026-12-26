# Gift Box Packing for Courier Delivery with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a gift box for courier delivery with gift wrapping, ensuring exactly one unit of required items and no extras.

## Possible Strategies
1. Identify items required by gift_wrap (decorative ribbon) and courier (cushioning pad)
2. Exclude items prohibited by gift_wrap (tasting samples)
3. Verify no other items are needed based on current order attributes
4. Seal the box only when required items are present and no extras

## Retrieved Lessons
- From multi-select-gb08-r09: When gift_wrap is true, include decorative ribbon (e). When courier is true, include cushioning pad (f). Avoid tasting samples (d) with gift_wrap.
- From multi-select-gb08-r11: Gift wrap requires decorative ribbon (e) and cookies (b) when first_order is true, but first_order is false here.
- From multi-select-gb08-r19: Membership and birthday attributes don't apply here (both false).

## Execution Checklist
1. Check if gift_wrap is true (yes) - pack decorative ribbon (e)
2. Check if courier is true (yes) - pack cushioning pad (f)
3. Confirm gift_wrap is true (yes) - exclude tasting sample (d)
4. Verify no other attributes (birthday, first_order, member) require additional items
5. Ensure box contains exactly [e, f] with no duplicates or extras
6. Call seal() when requirements are met

## Cautions
- Do not assume items are needed based on names (e.g., birthday card not needed when birthday is false)
- Avoid adding cookies (b) or tea (a) since first_order is false
- Never include tasting samples (d) with gift_wrap enabled
- Confirm courier cushioning (f) is included for delivery

Current observations and environment feedback always override this skill.
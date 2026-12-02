# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items required by gift_wrap and member attributes, and seal the box according to the store's fixed packing policy.

## Possible Strategies
Evaluate each shelf item against the current order attributes (gift_wrap=true, member=true) using the fixed policy that requires items based on up to two attributes. Prioritize items explicitly tied to gift wrapping and membership status.

## Retrieved Lessons
- pack-decorative-ribbon-and-cushioning-pad: Confirms decorative ribbon (e) is required when gift_wrap is true
- multi-select-gb02-r18: Indicates ribbon/cushioning logic is part of gift box packing profiles

## Execution Checklist
1. Check if gift_wrap is true (it is) and pack decorative ribbon (e) using the shared logic
2. Confirm no other items are required by the current attributes (member=true, gift_wrap=true)
3. Ensure the box contains exactly one unit of e and no other items
4. Call seal() when the box meets the criteria

## Cautions
Must avoid adding items not explicitly required by the current attributes; must not assume additional requirements beyond the two attributes (gift_wrap and member) in this profile

Current observations and environment feedback always override this skill.
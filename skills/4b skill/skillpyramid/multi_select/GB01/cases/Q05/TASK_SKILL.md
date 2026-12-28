# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal the gift box for the current order based on the store's fixed packing policy and the order's attributes.

## Possible Strategies
Evaluate each shelf item against the five attributes (birthday, member, first_order, gift_wrap, courier) to determine if it is required. Since none of the attributes are true in the current profile, no items are required.

## Retrieved Lessons
- **multi-select-gb01-r01**: Items are required based on attributes. When none are true, no items are required.
- **multi-select-gb01-r06**: If no attributes are true, items like `a`, `b`, `d`, `e`, `f`, `x`, and `y` are not required.
- **multi-select-gb01-r18**: Items are required based on specific attributes (e.g., `c` for birthday, `e` for gift_wrap). When none are true, these are not required.

## Execution Checklist
1. **Check attributes**: Confirm that `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` are all false.
2. **Determine required items**: Since none of the attributes are true, no items are required.
3. **Pack**: Do not pack any items (box remains empty).
4. **Seal**: Call `seal()` to complete the task, as the box contains exactly one unit of each required item (none) and no other items.

## Cautions
- Assumes no attributes are true. If any attribute is true, adjust packing accordingly.
- Do not pack items not explicitly required by the policy.
- Current observations and environment feedback always override this skill.
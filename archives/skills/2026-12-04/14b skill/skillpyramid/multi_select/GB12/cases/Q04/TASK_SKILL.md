# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for the gift box based on order attributes (birthday, member, etc.) and pack them exactly once before sealing.

## Possible Strategies
1. Parse order attributes (birthday, member, first_order, gift_wrap, courier)
2. Evaluate each shelf item against policy rules:
   - Birthday cards (item c) are required when birthday is true
   - Cookies (item b) are required when member is true
   - No other items are required in this specific order profile
3. Pack exactly one unit of each required item
4. Seal the box when all required items are packed

## Retrieved Lessons
- check-birthday-include-c: Birthday cards (item c) are required when birthday is true
- multi-select-gb12-r08: Cookies (item b) are required when member is true
- multi-select-gb12-r03: Avoid extraneous items unless explicitly required by attributes

## Execution Checklist
1. Confirm order attributes: birthday=true, member=true, first_order=false, gift_wrap=false, courier=false
2. Pack item b (Cookies) because member is true
3. Pack item c (Birthday card) because birthday is true
4. Ensure no other items are packed (a, d, e, f, x, y are not required in this profile)
5. Call seal() when exactly two items (b and c) are in the box with no duplicates or extras

## Cautions
- Do not add items not explicitly required by the current order attributes
- Ensure exactly one unit of each required item is packed
- Avoid using skills that reference attributes not present in this order profile
- Courier and first_order attributes are false in this case, so their associated items are not required

Current observations and environment feedback always override this skill.
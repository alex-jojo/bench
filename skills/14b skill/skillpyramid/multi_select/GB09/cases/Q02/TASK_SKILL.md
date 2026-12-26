# Gift Box Packing Policy Adapter

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with birthday and first_order attributes using attribute-specific inclusion rules while avoiding unneeded items.

## Possible Strategies
1. Evaluate each shelf item against order attributes using policy rules
2. Pack required items once based on attribute matches
3. Seal box only when all required items are present with no extras

## Retrieved Lessons
- pack-extra-cushioning-pad-for-courier: Demonstrates attribute-based item inclusion logic (item f when courier=true)
- multi-select-gb09-r07: Shows handling of birthday/first-order profiles (item c required when birthday=true)
- multi-select-gb09-r19: Indicates need for attribute-specific item evaluation (items a, b, c when birthday=true)

## Execution Checklist
1. Confirm order attributes: birthday=true, first_order=true, courier=false
2. Pack item c (Birthday card) because birthday=true
3. Pack items a (Tea) and b (Cookies) because first_order=true
4. Do not pack item f (Extra cushioning pad) because courier=false
5. Avoid all other items (d, e, x, y) as they are not required by current attributes
6. Seal box only when exactly one unit of a, b, c are present with no extras

## Cautions
- Do not assume item requirements based on names alone; strictly follow policy rules
- Courier delivery status does not apply here (courier=false)
- Verify all items against birthday and first_order attributes
- Historical failures show that missing item c when birthday=true leads to failure
- Including unneeded items like d, e, x, y will result in task failure

Current observations and environment feedback always override this skill.
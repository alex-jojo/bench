# Gift Box Packing for Birthday First-Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a birthday order from a first-time customer, including required items based on the profile attributes.

## Possible Strategies
1. Identify required items based on birthday and first_order attributes.
2. Pack each required item exactly once.
3. Seal the box when all required items are included and no extras.

## Retrieved Lessons
- **multi-select-gb02-r18**: Birthday orders require item c (Birthday card). First-time customers may require items a (Tea) and b (Cookies) if not members.
- **multi-select-gb02-r10**: First-time orders require items a (Tea) and b (Cookies). Birthday orders require item c (Birthday card).
- **multi-select-gb02-r13**: First-time orders with other attributes may include additional items, but not relevant here.

## Execution Checklist
1. Confirm current order attributes: birthday = true, first_order = true, gift_wrap = false, courier = false.
2. Pack item a (Tea) once (required for first_order).
3. Pack item b (Cookies) once (required for first_order).
4. Pack item c (Birthday card) once (required for birthday).
5. Verify no other items (d, e, f, x, y) are needed based on current attributes.
6. Call seal() when exactly one unit of a, b, and c are in the box with no extras.

## Cautions
- Do not include items e (Decorative ribbon) or f (Cushioning pad) as gift_wrap and courier are false.
- Ensure no duplicate items are packed.
- Verify that the box contains exactly three items (a, b, c) before sealing.

Current observations and environment feedback always override this skill.
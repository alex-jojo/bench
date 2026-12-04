# Gift Box Packing for Profile-04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing with profile-specific rules for orders with first_order = true, gift_wrap = true, and courier = true.

## Possible Strategies
1. Determine required items based on order attributes (first_order, gift_wrap, courier).
2. Pack each required item exactly once.
3. Seal the box when all requirements are met.

## Retrieved Lessons
- **multi-select-gb08-r07**: Confirms that `a` (Tea) and `b` (Cookies) are required when `first_order` is true. Other items like `c`, `d`, `x`, `y` are not needed.
- **multi-select-gb08-r10**: Indicates that `f` (Extra cushioning pad) is required when `courier` is true.
- **multi-select-gb08-r17**: Confirms that `e` (Decorative ribbon) is required when `gift_wrap` is true.

## Execution Checklist
1. Pack `a` (Tea) and `b` (Cookies) because `first_order` is true.
2. Pack `e` (Decorative ribbon) because `gift_wrap` is true.
3. Pack `f` (Extra cushioning pad) because `courier` is true.
4. Avoid packing any other items (`c`, `d`, `x`, `y`) as they are not required under the current profile.
5. Ensure the box contains exactly one unit of each required item (`a`, `b`, `e`, `f`) with no duplicates or omissions.
6. Call `seal()` only when all required items are present and no extras are included.

## Cautions
- Must avoid adding items not required by the profile's packing policy.
- Must not exceed one unit of any required item.
- If the box contains unneeded items (e.g., `c`, `d`, `x`, `y`), the task will fail despite correct required items.
- Verify that all required items are included before sealing, as missing any will result in failure.

Current observations and environment feedback always override this skill.
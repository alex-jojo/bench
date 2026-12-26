# Gift Box Policy for No-Active-Flags Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with all attributes (birthday, member, first_order, gift_wrap, courier) set to false, following the store's fixed packing policy.

## Possible Strategies
Evaluate each shelf item against the packing policy for no-active-flags scenarios. Pack only items explicitly required by the policy when no attributes are active, then seal the box.

## Retrieved Lessons
- multi-select-gb06-r16: Conditional logic for gift box packing profiles indicates items like `c` (Birthday card) are only required when `birthday` is true, which is not the case here.
- multi-select-gb06-r19: Sealing protocol for exact item counts confirms that sealing must occur only when all required items are present.
- multi-select-gb06-r15: Handling no-flags scenarios in packing policies suggests no items are required when all attributes are false.

## Execution Checklist
1. Confirm all order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`) are false.
2. Evaluate each shelf item against the packing policy:
   - No items are required when all attributes are false.
3. Ensure the box contains no items (since no items are required).
4. Call `seal()` to finalize the empty box.

## Cautions
- Requires explicit knowledge of the fixed packing policy to confirm no items are required when all attributes are false.
- Must avoid adding unneeded items even if they are on the shelf.
- Must account for the 12-call limit, including the `seal()` operation.

Current observations and environment feedback always override this skill.
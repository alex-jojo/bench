# Gift Box Packing Policy for No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal a gift box when no order attributes (birthday, member, first_order, gift_wrap, courier) are active. No items are required in this scenario.

## Possible Strategies
- Check all order attributes to confirm they are false.
- Pack no items since none are required by the policy.
- Seal the empty box as per the completion rule.

## Retrieved Lessons
- **Attribute-Driven Packing**: Items are required based on attribute combinations. With all attributes false, no items are required (from "gift-packing-procedure-based-on-order-attributes").
- **No Required Items**: When no attributes are true, the policy dictates no items are needed (from "multi-select-gb11-r08").

## Execution Checklist
1. **Check order attributes**: Confirm `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` are all false.
2. **Pack no items**: Since no attributes are true, no shelf items are required.
3. **Seal the box**: Call `seal()` immediately as the box contains exactly one unit of each required item (zero items).

## Cautions
- This policy assumes no attributes are active. If any attribute becomes true, re-evaluate required items.
- Sealing the empty box is allowed only when no items are required. Do not add unneeded items.
- The episode allows 12 calls, but sealing is reserved for the final step.
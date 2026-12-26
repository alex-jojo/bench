# Gift Box Packing Policy (No Active Flags)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing when no order attributes (birthday, member, first_order, gift_wrap, courier) are active, ensuring exactly one unit of each required item is packed and the box is sealed.

## Possible Strategies
Evaluate each shelf item against the order's attributes using the store's fixed policy. Since no attributes are active, verify that no items are required and seal the empty box.

## Retrieved Lessons
- **multi-select-gb01-r15**: Core rules for required items (c, e, f) depend on attributes (birthday, gift_wrap, courier), which are all false here.
- **multi-select-gb01-r20**: Courier delivery (f) is not required when `courier` is false.
- **multi-select-gb01-r03**: Unit-count verification confirms no items (a, b) are required when `member` and `first_order` are false.
- **multi-select-gb01-r08**: Profile-specific items (a, b) are excluded when no validation data is present.

## Execution Checklist
1. Confirm all order attributes (birthday, member, first_order, gift_wrap, courier) are false.
2. Evaluate each shelf item against the packing policy:
   - No items (c, e, f) are required due to inactive attributes.
   - No items (a, b) are required due to inactive `member`/`first_order`.
   - No profile-specific items (d, x, y) are required without explicit rules.
3. Ensure the box remains empty (no items packed).
4. Call `seal()` when the box contains exactly zero items (no required items).

## Cautions
- Assumes no hidden rules require items when all attributes are false.
- If order attributes change (e.g., `courier` becomes true), item `f` would be required.
- Always verify attribute status before sealing to avoid missing required items.

Current observations and environment feedback always override this skill.
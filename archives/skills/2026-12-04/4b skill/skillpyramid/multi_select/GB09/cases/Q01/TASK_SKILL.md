# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box when complete.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine if it's required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Use order attributes (birthday, courier, gift_wrap, first_order, member) to determine required items.
- **multi-select-gb09-r02**: Items are required based on combinations of attributes. For example, `first_order` and `member` both true require `a`, `b`, and `d`.

## Execution Checklist
- **Check attributes**: All attributes (birthday, member, first_order, gift_wrap, courier) are false in this profile.
- **Determine required items**: None of the attributes are true, so no items are required.
- **Pack items**: No items are packed (box remains empty).
- **Seal box**: Call `seal()` when the box contains exactly one unit of each required item (zero items in this case).

## Cautions
- **No required items**: If all attributes are false, no items are packed. The box remains empty.
- **Fixed policy**: The packing policy is fixed, and no exceptions are allowed unless explicitly stated.
- **Sealing condition**: Sealing is only allowed when the box contains exactly one unit of each required item. If no items are required, the box is empty and sealing is correct.
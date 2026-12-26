# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (birthday, first_order, gift_wrap, courier, member) to determine required items and ensure proper sealing.

## Possible Strategies
1. Identify required items using order attributes (birthday, gift_wrap).
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Uses attributes to determine inclusion.
- **multi-select-gb02-r02**: Item selection based on order profile (gift_wrap = true requires e).
- **multi-select-gb02-r17**: Attribute-driven packing rules (gift_wrap = true requires e).

## Execution Checklist
- **Check attributes**: birthday = false, gift_wrap = true, courier = false.
- **Determine required items**: Only e (Decorative ribbon) is required because gift_wrap is true.
- **Pack items**: Call `pack('e')` to add one unit of e.
- **Seal box**: Call `seal()` once the box contains exactly one unit of e and no others.

## Cautions
- Ensure no item is packed beyond one unit.
- Verify that all required items are included and unneeded items are excluded.
- Only seal when the box contains exactly the required items and no extras.
- Current environment feedback always overrides this skill.
# Gift Box Packing for First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for a first-order and seal the box according to the fixed packing policy.

## Possible Strategies
1. Identify required items based on order attributes (first_order is true, others are false).
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Gift-box-packing-policy**: Items are packed based on attribute conditions (e.g., first_order → Tea, Cookies).
- **multi-select-gb02-r02**: a (Tea) and b (Cookies) are required when first_order is true.
- **gift-box-packing-abstract**: Seal only when exactly one unit of each required item is present.

## Execution Checklist
- **Check order attributes**: first_order is true, others are false.
- **Determine required items**: a (Tea) and b (Cookies) are required.
- **Pack items**: Call `pack('a')` and `pack('b')`.
- **Seal box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Policy may require items based on up to two attributes; first_order does not automatically guarantee all items.
- Ensure no extra items are packed. Only required items (a and b) should be included.
- Seal only when the box contains exactly the required items and no others.
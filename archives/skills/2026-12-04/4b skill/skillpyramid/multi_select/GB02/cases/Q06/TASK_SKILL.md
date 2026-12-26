# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (birthday, first_order, gift_wrap, courier, member) to determine required items and ensure proper sealing.

## Possible Strategies
1. Identify required items based on order attributes (member, gift_wrap) and their interactions.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Evaluates attributes to determine item inclusion.
- **multi-select-gb02-r02**: Requires `e` (Decorative ribbon) if `gift_wrap` is true.
- **multi-select-gb02-r04**: Requires `a` and `b` if `member` and `first_order` are true, but `first_order` is false here.

## Execution Checklist
1. **Check attributes**: `member` is true, `gift_wrap` is true, `birthday` is false, `first_order` is false, `courier` is false.
2. **Determine required items**:
   - `e` (Decorative ribbon) is required because `gift_wrap` is true.
   - No other items are required based on current attributes.
3. **Pack items**:
   - Call `pack('e')` to add one unit of the required item.
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of the required item and no others.

## Cautions
- Assumes fixed packing policy; may need adjustments if item inclusion depends on unaccounted attributes.
- Ensure no extra items are packed. Only pack items explicitly required by the attributes.
- Verify that the box contains exactly the required items before sealing.
# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (birthday, first_order, gift_wrap, courier, member) to determine required items and ensure proper sealing.

## Possible Strategies
1. Identify required items based on current order attributes
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of every required item and no others

## Retrieved Lessons
- **multi-select-gb02-r02**: Items are required based on specific attributes (e.g., gift_wrap → decorative ribbon, courier → extra cushioning pad)
- **multi-select-gb02-r17**: Items are required when multiple attributes are true (e.g., courier and gift_wrap → extra cushioning pad)

## Execution Checklist
1. Check order attributes: birthday=false, member=true, first_order=false, gift_wrap=true, courier=true
2. Identify required items:
   - **e (Decorative ribbon)**: Required when gift_wrap is true
   - **f (Extra cushioning pad)**: Required when courier is true
3. Pack items:
   - Call `pack("e")`
   - Call `pack("f")`
4. Seal the box:
   - Call `seal()`

## Cautions
- Only pack items explicitly required by attributes
- Avoid adding unneeded items (e.g., birthday card, cookies, coaster)
- Ensure no extra items are packed
- Verify sealing occurs only after all required items are present
- Current environment feedback always overrides this skill
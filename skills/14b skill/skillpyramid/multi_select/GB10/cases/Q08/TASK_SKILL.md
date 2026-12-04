# Gift Box Packing Policy for Courier & Member Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing when order attributes include courier delivery (true) and store membership (true), following the fixed packing policy.

## Possible Strategies
1. Identify items required by active order attributes (courier, member)
2. Pack exactly one unit of each required item
3. Seal the box only when all required items are present and no extras

## Retrieved Lessons
- From multi-select-gb10-r18: Courier delivery requires Extra cushioning pad (item f). Member status doesn't directly affect item inclusion unless explicitly stated.
- From multi-select-gb10-r01: Avoid packing items not explicitly tied to order attributes (e.g., Tea, Cookies, Coaster in this case).
- From multi-select-gb10-r13: No standard items are required unless linked to specific attributes.

## Execution Checklist
1. Check order attributes: courier=true, member=true, birthday=false, gift_wrap=false, first_order=false
2. Apply packing policy:
   - Item f (Extra cushioning pad) is required when courier=true
   - No other items are required based on current attributes
3. Pack item f exactly once using `pack("f")`
4. Verify box contains only item f
5. Call `seal()` when requirements are met

## Cautions
- Do not include items not explicitly required by active attributes (e.g., a, b, d, e, x, y)
- Member status (true) does not add any required items in this profile
- Courier requirement (true) is the only active condition affecting item inclusion
- Always verify box contents before sealing to ensure no extras

Current observations and environment feedback always override this skill.
# Gift Box Packing Policy Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (courier, gift_wrap) and fixed policy, then seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes to identify required items (courier: true, gift_wrap: true)
2. Pack exactly one unit of each required item (e, f)
3. Seal the box when all required items are packed

## Retrieved Lessons
- **multi-select-gb12-r03**: Courier delivery requires item f (Extra cushioning pad), gift wrap requires item e (Decorative ribbon)
- **multi-select-gb12-r20**: Policy-based selection of items e (for gift_wrap) and f (for courier)
- **multi-select-gb12-r07**: Birthday card (c) is not required as birthday is false

## Execution Checklist
1. Confirm order attributes: courier=true, gift_wrap=true, birthday=false, first_order=false, member=false
2. Pack item e (Decorative ribbon) for gift_wrap=true
3. Pack item f (Extra cushioning pad) for courier=true
4. Verify no other items are required (a, b, c, d, x, y not needed based on attributes)
5. Seal the box with `seal()` when exactly one unit of e and f are present

## Cautions
- Avoid adding items not required by the packing policy (e.g., a, b, c, d, x, y)
- Do not include extra copies of any item
- Verify all required items (e, f) are present before sealing

Current observations and environment feedback always override this skill.
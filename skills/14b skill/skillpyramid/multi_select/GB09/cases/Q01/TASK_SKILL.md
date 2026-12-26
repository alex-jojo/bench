# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift box items based on observed order attributes while reusing standardized courier cushioning logic.

## Possible Strategies
Determine required items based on order attributes and fixed policy, pack one unit each, then seal.

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Includes item f (Extra cushioning pad) only when courier delivery is required.
- **multi-select-gb09-r07**: General packing framework emphasizing evidence-based item inclusion and exclusion.

## Execution Checklist
1. Check order attributes for explicit item requirements (birthday, gift_wrap, first_order, courier).
2. Apply courier-specific logic: pack item f only if courier is true.
3. Avoid items with zero reward in successful attempts (e.g., y, d, e, x in historical records).
4. Seal only when box contains exactly one unit of every required item and no extras.

## Cautions
- Policy may not align with intuitive expectations; do not assume item requirements based on name matches alone.
- No items are required when all order attributes are false.
- Ensure no unneeded items are included without evidence.

Current observations and environment feedback always override this skill.
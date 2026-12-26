# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items based on order attributes (birthday, courier, gift_wrap) and avoid unneeded items, sealing the box when all required items are included.

## Possible Strategies
1. Use conditional logic to determine required items based on order attributes
2. Follow strict rules to avoid unneeded items
3. Seal the box only when all required items are included with no extras

## Retrieved Lessons
- From conditional-item-pack: Pack item c (Birthday card) when birthday is true, item e (Decorative ribbon) when gift_wrap is true, and item f (Extra cushioning pad) when courier is true.
- From multi-select-gb07-r02: Verify that items a, b, d are only included if explicitly required by observed patterns (not applicable here).
- From multi-select-gb07-r13: Ensure no additional items (a, b, d, x, y) are packed unless required by attributes.

## Execution Checklist
1. Check if birthday is true (current order: true) → pack item c ("Birthday card")
2. Check if gift_wrap is true (current order: false) → skip item e
3. Check if courier is true (current order: true) → pack item f ("Extra cushioning pad")
4. Verify no other items (a, b, d, x, y) are packed
5. Ensure exactly one unit of each required item (c and f) is in the box
6. Call seal() when all requirements are met

## Cautions
- Do not assume item requirements based on item names alone; follow strict attribute-based rules
- Verify no duplicate items are packed
- Ensure all required items are included based on current order profile
- Avoid packing items a, b, d, x, y unless explicitly required by attributes

Current observations and environment feedback always override this skill.
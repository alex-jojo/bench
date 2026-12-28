# Gift Box Packing Policy for Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift box when gift wrap is true, based on order attributes like birthday, member status, and delivery method.

## Possible Strategies
1. Identify required items based on gift wrap being true and other attributes.
2. Pack each required item exactly once.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-box-packing-policy**: Determines item requirements based on up to two attributes.
- **multi-select-gb09-r11**: Requires items like e (Decorative ribbon) and y (Coaster) when gift wrap is true.
- **multi-select-gb09-r12**: Requires x (Brand sticker) when member is false.

## Execution Checklist
- Check if gift wrap is true (it is).
- Pack b (Cookies) because gift wrap is true.
- Pack c (Birthday card) because gift wrap is true.
- Pack e (Decorative ribbon) because gift wrap is true.
- Pack x (Brand sticker) because member is false.
- Pack y (Coaster) because gift wrap is true.
- Ensure no extra items are packed.
- Seal the box after confirming exactly one unit of each required item.

## Cautions
- Only pack items that meet the required conditions.
- Do not add extra items or multiple copies of required items.
- Sealing is restricted to the exact packing state.
- Current observations and environment feedback always override this skill.
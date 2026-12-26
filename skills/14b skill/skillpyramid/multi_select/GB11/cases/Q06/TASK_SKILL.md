# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item inclusion for gift boxes based on order attributes (member, gift_wrap, etc.)

## Possible Strategies
1. Evaluate order attributes (member: true, gift_wrap: true)
2. Apply conditional rules from historical data:
   - gift_wrap: true → include e (Decorative ribbon)
   - member: true → no explicit requirement for x (Brand sticker) based on available evidence
3. Pack required items once and seal the box

## Retrieved Lessons
- **multi-select-gb11-r09**: When gift_wrap is true, e (Decorative ribbon) is required. Avoid including x (Brand sticker) when member is false.
- **multi-select-gb11-r17**: When birthday is true, a (Tea), b (Cookies), and c (Birthday card) are required. Not applicable here since birthday is false.
- **multi-select-gb11-r19**: When gift_wrap is true, e (Decorative ribbon) is required. No evidence for x (Brand sticker) inclusion when member is true.

## Execution Checklist
1. Confirm order attributes: member: true, gift_wrap: true
2. Pack e (Decorative ribbon) once
3. Do not include x (Brand sticker) unless explicitly required by a confirmed rule (none found in this case)
4. Ensure no other items are included (a, b, c, d, f, x, y not required based on current attributes)
5. Call seal() when exactly one unit of required items is present

## Cautions
- Do not assume item requirements based on item names (e.g., "Brand sticker" does not automatically require x)
- Avoid including items not explicitly required by the observed conditions (e.g., x when member is true has no confirmed rule)
- Seal only when all required items are present and no unneeded items are added

Current observations and environment feedback always override this skill.
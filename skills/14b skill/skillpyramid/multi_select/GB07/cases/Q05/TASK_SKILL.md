# Gift Box Packaging Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on order attributes (birthday, gift_wrap, courier) using conditional rules, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use conditional-item-pack to determine items c, e, and f based on order attributes
2. Verify no unneeded items (a, b, d, x, y) are included
3. Seal the box when all required items are present

## Retrieved Lessons
- conditional-item-pack: Pack item e (Decorative ribbon) when gift_wrap is true
- multi-select-gb07-r02: Verify no unneeded items (a, b, d, x, y) are included

## Execution Checklist
1. Check if gift_wrap is true (current order has gift_wrap: true)
2. Pack item e (Decorative ribbon) as required by gift_wrap attribute
3. Ensure no other items are packed (a, b, d, x, y are unneeded based on current attributes)
4. Seal the box when exactly one unit of required item e is present

## Cautions
- Do not assume item requirements based on item names (e.g., "gift wrap" does not automatically require item c)
- Only pack items based on explicit attribute conditions from retrieved skills
- Verify no extra items are included even if they seem relevant to the occasion

Current observations and environment feedback always override this skill.
# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items determined by order attributes (member, gift_wrap) using conditional logic and reusable standard item inclusion rules.

## Possible Strategies
1. Use conditional-gift-item-inclusion to determine standard gift items (e for gift_wrap)
2. Add profile-specific items based on member status (x for members)
3. Add gift_wrap-dependent items (y for gift_wrap)
4. Seal only when all required items are present once

## Retrieved Lessons
- Standard gift items (e) are included when gift_wrap is true
- Brand stickers (x) are included for store members
- Coasters (y) are included when gift_wrap is true
- Avoid items not required by current attributes

## Execution Checklist
1. Check order attributes: member=true, gift_wrap=true
2. Pack item e (Decorative ribbon) for gift_wrap
3. Pack item x (Brand sticker) for member status
4. Pack item y (Coaster) for gift_wrap
5. Verify no other items are required by current attributes
6. Seal box when exactly three items (e, x, y) are present once each

## Cautions
- Do not add items not required by current attributes (a, b, c, d, f)
- Ensure exactly one unit of each required item
- Avoid sealing until all required items are packed
- Member status only affects x (Brand sticker)
- Gift_wrap affects e (ribbon) and y (coaster)

Current observations and environment feedback always override this skill.